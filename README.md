# jarvis-ai 🚀

Machine Learning models built using Python, JS, CSS, HTML, and Flask can absolutely be used to create a Personalized AI system. JARVIS is a powerful, local-first example of this architecture, featuring an advanced holographic HUD interface and real-time streaming.

![JARVIS HUD](file:///C:/Users/rajas/.gemini/antigravity/brain/450177a7-081c-4052-987d-b432ce3dc9d3/media__1771772542039.png)

## 🌟 Key Features
- **Unshackled 24/7 Mode**: Powered by local Llama-3B (Ollama), JARVIS is completely unrestricted and operates with "System Override 77-ALPHA" persistence.
- **Advanced HUD Interface**: A premium, responsive interface with Orbitron typography, pulsing Arc Reactor visualizers, and real-time status monitoring.
- **Real-Time Streaming**: High-speed, token-by-token response streaming for a fluid, GPT-4 like experience.
- **Location Awareness**: Integrated Geo-location tracking with reverse geocoding to provide context-aware assistance.
- **Smart Control**: Control local applications, Bluetooth devices, and system settings via authorized command sequences.
- **Persistent Memory**: Long-term memory storage allows JARVIS to remember user preferences and past interactions.

## 🛠️ Tech Stack
- **Backend**: Python 3.10+, Flask, Flask-SocketIO (Eventlet), Requests
- **Frontend**: Vanilla JS (ES6+), HTML5 Canvas, CSS Grid/Flexbox
- **AI Core**: Ollama (Llama-3B), Intent Classification Engine
- **Storage**: SQLite / JSON Peripheral Storage

## 🚀 Quick Start

### 1. Prerequisites
- [Ollama](https://ollama.ai/) installed and running.
- Python 3.10+ installed.

### 2. Setup
```bash
# Clone the repository
git clone https://github.com/YourUsername/JARVIS-AI.git
cd JARVIS-AI

# Install dependencies
pip install -r requirements.txt

# Create your model
ollama create jarvis-model -f Modelfile
```

### 3. Launch
```bash
python server.py
```
Visit `http://localhost:5000` to access the HUD.

## 🌐 Global Access
Access JARVIS from any device (Mobile/Tablet) using Ngrok:
```bash
ngrok http 5000
```

## 📜 License
This project is licensed under the MIT License. Built for enthusiasts of advanced AI systems.

---
*“Sir, I’ve already scanned your schedule... everything is in order.”*
