# JARVIS - Complete Feature Guide

## 🎤 Voice Interface
**URL:** http://localhost:5000

1. Click microphone button
2. Speak your command
3. JARVIS responds with voice visualization

---

## 👤 Personal Data Management

**Store Your Info:**
- "Remember my name is Alex"
- "My favorite color is blue"
- "I live in New York"
- "Add my age as 25"

**Retrieve Info:**
- "What's my name?"
- "What's my favorite color?"
- "Where do I live?"

**Add Contacts:**
- "Add contact: John, phone 555-1234"
- "Remember Sarah's email is sarah@example.com"

**Register Devices:**
- "Add device: Living Room Lights, type smart-bulb"
- "Register my laptop as work device"

---

## 📅 Schedule Management

**Add Events:**
- "Schedule meeting tomorrow at 2 PM"
- "Add appointment on Friday at 10 AM"
- "Create event: Team lunch, next Monday, 12:30 PM"

**Recurring Events:**
- "Set daily standup at 9 AM"
- "Weekly meeting every Monday at 3 PM"
- "Remind me to workout every weekday at 6 PM"

**View Schedule:**
- "What's on my schedule today?"
- "Show my events for this week"
- "Do I have anything tomorrow?"

**Complete/Cancel:**
- "Mark meeting as done"
- "Cancel my 2 PM appointment"

---

## 🏠 Device Control

**Basic Commands:**
- "Open browser"
- "Open notepad"
- "What time is it?"
- "What's the date?"
- "Check system info"

---

## 📚 Knowledge & AI

**Wikipedia Queries:**
- "What is Python?"
- "Tell me about Albert Einstein"
- "Explain quantum physics"

**Conversations:**
- "Hello JARVIS"
- "How are you?"
- "Thank you"
- General questions (uses Llama if model installed)

---

## 🧠 Memory Features

**Store Memories:**
- "Remember I like coffee in the morning"
- "Save note: Project deadline is next Friday"

**Recall Memories:**
- "What do you remember about me?"
- "Show my notes"

---

## ⚙️ System Commands

**Status:**
- "What's your status?"
- "System health"
- "Show active modules"

**Help:**
- Type `help` in voice interface
- Ask "What can you do?"

---

## 🎨 UI Features

✅ Circular voice visualizer (JARVIS-style)
✅ Real-time transcripts
✅ Connection status indicator
✅ Smooth animations
✅ Dark themed interface

---

## 📱 Browser Requirements

**Best**: Chrome, Edge (full speech recognition support)
**Works**: Firefox, Safari (may need manual permissions)

---

## 🔧 Optional: Llama Model

For full conversational AI without Wikipedia:

1. Download `.gguf` model from Hugging Face
2. Place in `models/` folder
3. Update `.env`:
   ```
   LLAMA_MODEL_PATH=models/llama-model.gguf
   ```

**Without model:** Uses Wikipedia for facts + simple responses

---

## 🎯 Quick Start

```powershell
# Start server
python server.py

# Open browser
http://localhost:5000

# Click microphone and speak!
```

Enjoy your personal JARVIS! 🚀
