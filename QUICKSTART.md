# JARVIS Quick Start Guide

## 🚀 Installation (3 Simple Steps)

### 1. Run Setup
```bash
cd c:\new_project
setup.bat
```

### 2. Add API Key
Edit `.env` file:
```env
OPENAI_API_KEY=your_actual_key_here
```

Get your API key from: https://platform.openai.com/api-keys

### 3. Start JARVIS
```bash
python run_jarvis.py
```

---

## 💬 Basic Commands

Once JARVIS is running:

| Command | Description |
|---------|-------------|
| `help` | Show all commands |
| `voice` | Enable voice input |
| `text` | Switch back to text |
| `status` | System health check |
| `reminders` | List active reminders |
| `memories` | Show memory stats |
| `exit` | Shut down JARVIS |

---

## 📝 Example Conversations

### 💭 Ask Questions
```
You: What's the capital of Japan?
JARVIS: The capital of Japan is Tokyo.
```

### 🧠 Use Memory
```
You: Remember my favorite food is pizza
JARVIS: I'll remember that your favorite food is pizza.

You: What's my favorite food?
JARVIS: Your favorite food is pizza.
```

### ⏰ Set Reminders
```
You: Remind me to take a break in 10 minutes
JARVIS: Reminder set: take a break

[After 10 minutes]
🔔 Reminder: take a break
```

### 🔧 System Actions
```
You: Open the browser
JARVIS: Opened browser to https://www.google.com

You: What time is it?
JARVIS: The current time is 8:30 PM
```

---

## ⚙️ Configuration

Edit `.env` to customize:

```env
# Choose AI model
AI_MODEL=gpt-3.5-turbo        # Fast & cheap
AI_MODEL=gpt-4                # More intelligent

# Enable/disable features
ENABLE_VOICE=true             # Voice interaction
ENABLE_REMINDERS=true         # Task reminders
ENABLE_LONG_TERM_MEMORY=true  # Persistent memory

# Security
SAFE_MODE=true                # Extra safety
```

---

## 🐛 Troubleshooting

### "OpenAI API key not found"
→ Edit `.env` and add: `OPENAI_API_KEY=your_key`

### "Voice input not available"
→ Install PyAudio: Download from https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio

### "Module not found" errors
→ Run: `pip install -r requirements.txt`

### Check if working correctly
→ Run: `python test_imports.py` (after installing dependencies)

---

## 📚 Learn More

- Full documentation: `README.md`
- System architecture: `walkthrough.md`
- All files in: `c:\new_project`

---

**🎉 You're ready to use JARVIS!**

Run `python run_jarvis.py` and start chatting!
