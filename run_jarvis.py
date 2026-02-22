"""
JARVIS/NURAVISE - AI Personal Assistant
Main entry point to start the system
"""

import sys
import os
from pathlib import Path

# Fix Windows encoding issues
if sys.platform == 'win32':
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')
    os.environ['PYTHONIOENCODING'] = 'utf-8'

from colorama import init, Fore, Style

# Initialize colorama for Windows
init(autoreset=True)

# Add project root to path
PROJECT_ROOT = Path(__file__).parent
sys.path.insert(0, str(PROJECT_ROOT))

import config
from backend.utils.logger import setup_logger
from backend.main import JarvisController

logger = setup_logger(__name__, config.LOG_FILE, config.LOG_LEVEL)


def print_banner():
    """Display startup banner"""
    banner = f"""
{Fore.CYAN}╔══════════════════════════════════════════════════════════╗
║                                                          ║
║      {Fore.GREEN}██╗ █████╗ ██████╗ ██╗   ██╗██╗███████╗{Fore.CYAN}        ║
║      {Fore.GREEN}██║██╔══██╗██╔══██╗██║   ██║██║██╔════╝{Fore.CYAN}        ║
║      {Fore.GREEN}██║███████║██████╔╝██║   ██║██║███████╗{Fore.CYAN}        ║
║      {Fore.GREEN}██║██╔══██║██╔══██╗╚██╗ ██╔╝██║╚════██║{Fore.CYAN}        ║
║      {Fore.GREEN}██║██║  ██║██║  ██║ ╚████╔╝ ██║███████║{Fore.CYAN}        ║
║      {Fore.GREEN}╚═╝╚═╝  ╚═╝╚═╝  ╚═╝  ╚═══╝  ╚═╝╚══════╝{Fore.CYAN}        ║
║                                                          ║
║            {Fore.YELLOW}Just A Rather Very Intelligent System{Fore.CYAN}       ║
║                                                          ║
║               {Fore.WHITE}Modular AI Personal Assistant{Fore.CYAN}             ║
║                                                          ║
╚══════════════════════════════════════════════════════════╝{Style.RESET_ALL}
    """
    print(banner)


def print_help():
    """Display help message"""
    help_text = f"""
{Fore.YELLOW}Available Commands:{Style.RESET_ALL}
  {Fore.GREEN}voice{Style.RESET_ALL}        - Switch to voice input mode
  {Fore.GREEN}text{Style.RESET_ALL}         - Switch to text input mode
  {Fore.GREEN}status{Style.RESET_ALL}       - Show system status
  {Fore.GREEN}help{Style.RESET_ALL}         - Show this help message
  {Fore.GREEN}reminders{Style.RESET_ALL}    - List active reminders
  {Fore.GREEN}memories{Style.RESET_ALL}     - Show memory statistics
  {Fore.GREEN}clear{Style.RESET_ALL}        - Clear screen
  {Fore.GREEN}exit{Style.RESET_ALL}         - Shut down {config.JARVIS_NAME}

{Fore.YELLOW}Example Queries:{Style.RESET_ALL}
  • "What's the weather like today?"
  • "Remember my favorite color is blue"
  • "What's my favorite color?"
  • "Remind me to drink water in 5 minutes"
  • "Open the browser"
  • "What's your status?"
    """
    print(help_text)


def interactive_mode(controller: JarvisController):
    """Run interactive CLI mode"""
    voice_mode = False
    
    print(f"\n{Fore.GREEN}System initialized successfully!{Style.RESET_ALL}")
    print(f"{Fore.CYAN}Type 'help' for commands or start chatting with {config.JARVIS_NAME}{Style.RESET_ALL}\n")
    
    # Initial greeting
    greeting = f"Hello! I'm {config.JARVIS_NAME}, your personal AI assistant. How can I help you today?"
    print(f"{Fore.YELLOW}{config.JARVIS_NAME}:{Style.RESET_ALL} {greeting}\n")
    
    if config.ENABLE_VOICE and controller.voice and controller.voice.is_available().get('tts'):
        controller.voice.speak(greeting)
    
    while True:
        try:
            # Get input
            if voice_mode and controller.voice:
                print(f"{Fore.MAGENTA}[Listening...]{Style.RESET_ALL}")
                user_input = controller.voice.listen()
                if not user_input:
                    print(f"{Fore.RED}[No speech detected or error]{Style.RESET_ALL}")
                    continue
                print(f"{Fore.BLUE}You:{Style.RESET_ALL} {user_input}")
            else:
                user_input = input(f"{Fore.BLUE}You:{Style.RESET_ALL} ").strip()
            
            if not user_input:
                continue
            
            # Handle special commands
            if user_input.lower() == 'exit':
                print(f"\n{Fore.YELLOW}Shutting down {config.JARVIS_NAME}... Goodbye!{Style.RESET_ALL}")
                controller.shutdown()
                break
            
            elif user_input.lower() == 'help':
                print_help()
                continue
            
            elif user_input.lower() == 'clear':
                os.system('cls' if os.name == 'nt' else 'clear')
                print_banner()
                continue
            
            elif user_input.lower() == 'voice':
                if controller.voice and controller.voice.is_available().get('stt'):
                    voice_mode = True
                    print(f"{Fore.GREEN}Voice mode enabled{Style.RESET_ALL}")
                else:
                    print(f"{Fore.RED}Voice input not available{Style.RESET_ALL}")
                continue
            
            elif user_input.lower() == 'text':
                voice_mode = False
                print(f"{Fore.GREEN}Text mode enabled{Style.RESET_ALL}")
                continue
            
            elif user_input.lower() == 'status':
                status = controller.get_status()
                print(f"\n{Fore.CYAN}=== System Status ==={Style.RESET_ALL}")
                print(f"Uptime: {status.get('uptime', 'N/A')}")
                print(f"Modules: {status['modules']['healthy']}/{status['modules']['total']} healthy")
                print(f"\nSystem Health:")
                for key, value in status.get('system_health', {}).items():
                    print(f"  {key}: {value}")
                print()
                continue
            
            elif user_input.lower() == 'reminders':
                if controller.reminders:
                    active = controller.reminders.list_reminders(active_only=True)
                    print(f"\n{Fore.CYAN}=== Active Reminders ==={Style.RESET_ALL}")
                    if active:
                        for rem in active:
                            print(f"  • {rem['message']} at {rem['remind_at']}")
                    else:
                        print("  No active reminders")
                    print()
                continue
            
            elif user_input.lower() == 'memories':
                if controller.memory:
                    stats = controller.memory.get_stats()
                    print(f"\n{Fore.CYAN}=== Memory Statistics ==={Style.RESET_ALL}")
                    print(f"Short-term memories: {stats['short_term_count']}")
                    print(f"Long-term memories: {stats['long_term_count']}")
                    print(f"Categories: {', '.join(stats['categories'])}")
                    print()
                continue
            
            # Process normal input
            response = controller.process_input(user_input, use_voice=voice_mode)
            
            # Display response
            text = response.get('text', 'No response')
            print(f"{Fore.YELLOW}{config.JARVIS_NAME}:{Style.RESET_ALL} {text}\n")
            
        except KeyboardInterrupt:
            print(f"\n\n{Fore.YELLOW}Shutting down {config.JARVIS_NAME}... Goodbye!{Style.RESET_ALL}")
            controller.shutdown()
            break
        
        except Exception as e:
            logger.error(f"Error in interactive mode: {e}")
            print(f"{Fore.RED}Error: {e}{Style.RESET_ALL}\n")


def main():
    """Main entry point"""
    try:
        # Display banner
        print_banner()
        
        # Check for API key
        if not config.OPENAI_API_KEY:
            print(f"{Fore.YELLOW}⚠️  Warning: OpenAI API key not found!{Style.RESET_ALL}")
            print(f"   Create a .env file and add: OPENAI_API_KEY=your_key_here")
            print(f"   Or set it as an environment variable\n")
        
        # Initialize controller
        print(f"{Fore.CYAN}Initializing modules...{Style.RESET_ALL}")
        controller = JarvisController()
        
        # Start interactive mode
        interactive_mode(controller)
        
    except Exception as e:
        logger.error(f"Fatal error: {e}")
        print(f"\n{Fore.RED}Fatal Error: {e}{Style.RESET_ALL}")
        print(f"Check {config.LOG_FILE} for details")
        sys.exit(1)


if __name__ == '__main__':
    main()
