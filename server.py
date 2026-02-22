"""
JARVIS Web Server
Flask server with WebSocket support for voice-enabled frontend
"""

import eventlet
eventlet.monkey_patch()

from flask import Flask, render_template, send_from_directory, request, jsonify
from flask_socketio import SocketIO, emit
import os
import sys
from pathlib import Path
from typing import Dict, Any, List, Optional, cast

# Fix Windows encoding issues
if sys.platform == 'win32':
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')
    os.environ['PYTHONIOENCODING'] = 'utf-8'

# Add project root to path
PROJECT_ROOT = Path(__file__).parent
sys.path.insert(0, str(PROJECT_ROOT))

import config
from backend.utils.logger import setup_logger
from backend.main import JarvisController

# Initialize Flask app
app = Flask(__name__, 
            static_folder='frontend',
            template_folder='frontend')
app.config['SECRET_KEY'] = 'jarvis-secret-key-change-in-production'

# Initialize SocketIO with increased timeouts for local LLM latency
socketio = SocketIO(app, 
                    cors_allowed_origins="*",
                    async_mode='eventlet',
                    ping_timeout=120,
                    ping_interval=25)

# Initialize logger
logger = setup_logger(__name__, config.LOG_FILE, config.LOG_LEVEL)

# Initialize JARVIS controller
jarvis = None

def init_jarvis():
    """Initialize JARVIS controller"""
    global jarvis
    try:
        logger.info("Initializing JARVIS backend...")
        jarvis = JarvisController()
        logger.info("JARVIS backend initialized successfully")
    except Exception as e:
        logger.error(f"Failed to initialize JARVIS: {e}")
        jarvis = None


@app.route('/')
def index():
    """Serve main page"""
    return send_from_directory('frontend', 'index.html')


@app.route('/api/register', methods=['POST'])
def register():
    """Register new user"""
    # Local variable for type narrowing
    controller = jarvis
    if not controller:
        return jsonify({'error': 'Backend not initialized'}), 500
    
    db = controller.db
    if not db:
        return jsonify({'error': 'Database not initialized'}), 500
    
    data = request.json
    name = data.get('username', '').strip()
    email = data.get('email', '').strip().lower()
    password = data.get('password', '').strip()
    model_name = data.get('model_name', 'JARVIS').strip()
    
    logger.info(f"Register request for email: {email}, user: {name}")
    
    if not all([name, email, password]):
        return jsonify({'error': 'Missing fields'}), 400
        
    # Check if email exists
    existing = db.get_user_by_email(email)
    if existing:
        logger.warning(f"Registration failed: Email {email} already exists")
        return jsonify({'error': 'Email already registered'}), 409
        
    success = db.add_user(name, password, email, model_name)
    if success:
        logger.info(f"User {name} ({email}) registered successfully")
        return jsonify({'success': True, 'message': 'Account created'}), 201
    
    logger.error("Registration failed: Database error")
    return jsonify({'error': 'Database error'}), 500

@app.route('/api/login', methods=['POST'])
def login():
    """Login user"""
    controller = jarvis
    if not controller:
        return jsonify({'error': 'Backend not initialized'}), 500
        
    db = controller.db
    if not db:
        return jsonify({'error': 'Database not ready'}), 503

    data = request.json
    email = data.get('email', '').strip().lower()
    password = data.get('password', '').strip()
    
    # Verify using Email directly
    user_data = db.get_user_by_email(email)
    
    if user_data and db.verify_user(email, password):
         return jsonify({
            'success': True, 
            'user': {
                'name': user_data['name'],
                'model_name': user_data.get('model_name', 'JARVIS'),
                'email': user_data['email']
            }
        })
            
    return jsonify({'error': 'Invalid credentials'}), 401
    
@app.route('/api/check_auth', methods=['GET'])
def check_auth():
    # Simple check if backend is alive
    controller = jarvis
    if controller:
        db = controller.db
        if db:
            return jsonify({'status': 'online', 'users_count': db.count_users()})
    return jsonify({'status': 'offline', 'error': 'Database unavailable'}), 503

@app.route('/<path:path>')
def serve_static(path):
    """Serve static files"""
    return send_from_directory('frontend', path)


@socketio.on('connect')
def handle_connect():
    """Handle client connection"""
    logger.info("Client connected")
    emit('connected', {'status': 'connected'})


@socketio.on('disconnect')
def handle_disconnect():
    """Handle client disconnection"""
    logger.info("Client disconnected")

@socketio.on('start_voice_auth')
def handle_voice_auth_start(data):
    """Start 2FA Voice Verification"""
    controller = jarvis
    if not controller:
         return
    
    user_data = data.get('user')
    if user_data:
        # Use boolean for mode
        setattr(controller, 'voice_auth_mode', True)
        setattr(controller, 'voice_auth_step', 'start')
        setattr(controller, 'voice_auth_target_user', user_data)
        
        # Trigger first response (Greeting)
        response = controller._handle_voice_auth('')
        emit('response', response)


@socketio.on('user_input')
def handle_user_input(data):
    """
    Handle user voice input from frontend
    
    Args:
        data: Dictionary with 'text' field containing user input
    """
    try:
        user_text = data.get('text', '')
        logger.info(f"Received user input: {user_text}")
        
        if not jarvis:
            emit('response', {
                'text': 'JARVIS backend is not initialized',
                'error': True
            })
            return
        
        # Process input through JARVIS
        # Exclude system commands from AI streaming
        user_lower = user_text.lower()
        is_system_cmd = any(w in user_lower for w in ["reset memory", "forget everything", "clear context", "status", "where is 24/7"])
        
        is_ai_query = (any(w in user_lower for w in ["what", "who", "how", "explain", "tell", "describe", "why", "where", "can you"]) or "?" in user_text) and not is_system_cmd
        
        if is_ai_query:
            logger.info("Starting AI stream for query...")
            emit('stream_start', {'text': ''})
            full_response = []
            try:
                for token in jarvis.process_input_stream(user_text):
                    if token:
                        full_response.append(token)
                        emit('stream_token', {'token': token})
                
                if not full_response:
                    logger.warning("Stream yielded no tokens. Falling back to standard query.")
                    response = jarvis.process_input(user_text, use_voice=False)
                    response_text = response.get('text', 'I am silent for now.')
                    emit('response', {'text': response_text, 'success': True})
                else:
                    response_text = "".join(full_response)
                    logger.info(f"Stream complete. Length: {len(response_text)}")
                    emit('stream_end', {'full_text': response_text})
            except Exception as e:
                logger.error(f"Streaming failed: {e}")
                emit('response', {'text': f"Streaming encountered an error: {e}", 'error': True})
        else:
            response = jarvis.process_input(user_text, use_voice=False)
            
            if isinstance(response, dict):
                response_text = response.get('text', '')
                ui_data = response.get('ui_data')
                response_data = response.get('data', {})
                emotion = response.get('emotion')
            else:
                response_text = str(response)
                ui_data = None
                response_data = {}
                emotion = None
                
            if not response_text:
                response_text = "I processed your request but have no response."
                
            logger.info(f"Sending response: {response_text[0:50]}...")
                
            emit('response', {
                'text': response_text,
                'data': response_data,
                'success': True,
                'emotion': emotion,
                'ui_data': ui_data
            })
            
            if ui_data:
                emit('emotion_update', ui_data)
        
    except Exception as e:
        logger.error(f"Error processing user input: {e}")
        emit('response', {
            'text': f'Error: {str(e)}',
            'error': True
        })

@socketio.on('location_update')
def handle_location_update(data):
    """Handle precise location data from client"""
    if not jarvis or jarvis.location is None:
        return
        
    lat = data.get('lat')
    lon = data.get('lon')
    city = data.get('city')
    
    if lat is not None and lon is not None:
        jarvis.location.update_precise_location(lat, lon, city)
        logger.info(f"Location updated from client: {city or 'Unknown'} ({lat}, {lon})")


def main():
    """Start the web server"""
    try:
        # Initialize JARVIS
        init_jarvis()
        
        # Start server with robust port handling
        default_port = int(os.getenv('WEB_SERVER_PORT', 5000))
        port = default_port
        
        # Print banner
        print(f"\n{'='*70}")
        print(f"   [START] JARVIS AI SYSTEM - ONLINE")
        print(f"{'='*70}")
        print(f"   ►  Web Interface:   http://localhost:{port}")
        print(f"   ►  Voice Mode:      Active")
        print(f"   ►  AI Engine:       {os.getenv('AI_MODEL', 'Local')}")
        print(f"{'='*70}")
        print(f"\n   Instruction:")
        print(f"   1. Open your browser to http://localhost:{port}")
        print(f"   2. Press Ctrl+Shift+R to ensure latest version")
        print(f"   3. Click the microphone and speak")
        print(f"\n   Logs:")
        
        # Run server
        socketio.run(app, host='0.0.0.0', port=port, debug=False, allow_unsafe_werkzeug=True)
        
    except KeyboardInterrupt:
        logger.info("Server shutting down...")
        print("\n\n   🛑 Shutting down JARVIS server...")
        if jarvis:
            jarvis.shutdown()
        print("   ✓ Shutdown complete. Goodbye!\n")
    except Exception as e:
        logger.error(f"Server error: {e}")
        print(f"\n   ❌ Critical Error: {e}")
        print("   Please check logs for details.\n")


if __name__ == '__main__':
    main()
