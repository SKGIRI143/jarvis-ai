"""
JARVIS/NURAVISE Configuration Management
Centralizes all configuration settings from environment variables
"""

import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Project Root
PROJECT_ROOT = Path(__file__).parent

# AI Configuration
OPENAI_API_KEY = os.getenv('OPENAI_API_KEY', '')
AI_MODEL = os.getenv('AI_MODEL', 'gpt-3.5-turbo')
MAX_TOKENS = int(os.getenv('MAX_TOKENS', '1000'))
TEMPERATURE = float(os.getenv('TEMPERATURE', '0.7'))

# System Configuration
JARVIS_NAME = os.getenv('JARVIS_NAME', 'JARVIS')
ASSISTANT_PERSONALITY = os.getenv('ASSISTANT_PERSONALITY', 'professional_friendly')

# Voice Settings
ENABLE_VOICE = os.getenv('ENABLE_VOICE', 'true').lower() == 'true'
TTS_RATE = int(os.getenv('TTS_RATE', '150'))
TTS_VOLUME = float(os.getenv('TTS_VOLUME', '0.9'))
TTS_VOICE_MALE = int(os.getenv('TTS_VOICE_MALE', '0'))
TTS_VOICE_FEMALE = int(os.getenv('TTS_VOICE_FEMALE', '1'))
CURRENT_VOICE_GENDER = os.getenv('CURRENT_VOICE_GENDER', 'male') # 'male' or 'female'
TTS_VOICE_ID = int(os.getenv('TTS_VOICE_ID', '0'))

# Memory Settings
ENABLE_LONG_TERM_MEMORY = os.getenv('ENABLE_LONG_TERM_MEMORY', 'true').lower() == 'true'
MEMORY_STORE_PATH = PROJECT_ROOT / os.getenv('MEMORY_STORE_PATH', 'data/memory_store.json')

# Reminders & Tasks
ENABLE_REMINDERS = os.getenv('ENABLE_REMINDERS', 'true').lower() == 'true'
REMINDERS_PATH = PROJECT_ROOT / os.getenv('REMINDERS_PATH', 'data/reminders.json')
REMINDER_CHECK_INTERVAL = int(os.getenv('REMINDER_CHECK_INTERVAL', '30'))

# Security
ENABLE_COMMAND_VALIDATION = os.getenv('ENABLE_COMMAND_VALIDATION', 'true').lower() == 'true'
REQUIRE_CONFIRMATION = os.getenv('REQUIRE_CONFIRMATION', 'true').lower() == 'true'
SAFE_MODE = os.getenv('SAFE_MODE', 'true').lower() == 'true'
JARVIS_PASSWORD = os.getenv('JARVIS_PASSWORD', '')

# Automation
ENABLE_IOT = os.getenv('ENABLE_IOT', 'false').lower() == 'true'
IOT_WHITELIST = [i.strip() for i in os.getenv('IOT_WHITELIST', 'open_browser,system_info,open_app').split(',') if i.strip()]

# Logging
LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')
LOG_FILE = PROJECT_ROOT / os.getenv('LOG_FILE', 'logs/jarvis.log')

# JARVIS Works / Features
JARVIS_WORKS = [
    "Conversational AI (GenAI & NLP)",
    "Voice Interaction (Male/Female voices)",
    "Continuous 24/7 Listening Mode",
    "Persistent Memory & Learning",
    "SQL Database (Cloud-ready)",
    "IoT & Bluetooth Device Control",
    "Task Scheduling & Reminders",
    "Information Retrieval (Wikipedia)",
    "System & Application Automation",
    "Sleep Mode (Text-only responses)"
]

# Ensure directories exist
(PROJECT_ROOT / 'data').mkdir(exist_ok=True)
(PROJECT_ROOT / 'logs').mkdir(exist_ok=True)
