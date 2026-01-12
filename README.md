# Voice AI Assistant 🎤🤖

A complete voice-based AI assistant for Windows that listens to your voice commands, executes system operations, and provides intelligent conversational responses.

## 📋 Table of Contents
- [Features](#features)
- [Technologies Used](#technologies-used)
- [Project Structure](#project-structure)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Usage](#usage)
- [Available Commands](#available-commands)
- [Troubleshooting](#troubleshooting)
- [Contributing](#contributing)

---

## ✨ Features

- **Voice Recognition**: Converts speech to text using Google Speech Recognition API
- **Text-to-Speech**: Speaks responses using offline voice synthesis (pyttsx3)
- **System Commands**: Execute Windows system commands safely
  - Open applications (Chrome, Notepad, Calculator)
  - Browse websites (YouTube, Google)
  - System operations (Shutdown, Restart, Sleep)
- **Conversational AI**: Handles greetings, questions, and general conversation
- **Time & Date**: Ask for current time and date
- **Modular Architecture**: Clean, well-organized, and maintainable code
- **Error Handling**: Graceful error handling with informative logging
- **Beginner-Friendly**: Extensive comments and documentation

---

## 🛠️ Technologies Used

| Technology | Purpose | Version |
|------------|---------|---------|
| **Python** | Core programming language | 3.10+ |
| **SpeechRecognition** | Convert speech to text | 3.10.0 |
| **pyttsx3** | Offline text-to-speech | 2.90 |
| **PyAudio** | Audio input from microphone | 0.2.13 |
| **OpenAI** | Advanced AI capabilities (optional) | 1.12.0 |

---

## 📁 Project Structure

```
voice_ai_assistant/
│
├── venv/                      # Virtual environment (created during setup)
│
├── main.py                    # Main controller - entry point
├── speech_to_text.py          # Speech recognition module
├── text_to_speech.py          # Text-to-speech module
├── command_processor.py       # System command handler
├── ai_brain.py                # AI logic and response generation
│
├── requirements.txt           # Project dependencies
└── README.md                  # This file
```

### Module Descriptions

- **main.py**: Orchestrates all modules and runs the main loop
- **speech_to_text.py**: Captures audio from microphone and converts to text
- **text_to_speech.py**: Converts text responses to speech output
- **command_processor.py**: Detects and executes system commands
- **ai_brain.py**: Processes conversational input and generates responses

---

## 📦 Prerequisites

- **Operating System**: Windows 10/11
- **Python**: Version 3.10 or higher
- **Microphone**: Working microphone for voice input
- **Internet**: Required for Google Speech Recognition API
- **Speakers/Headphones**: For audio output

---

## 🚀 Installation

Follow these steps carefully to set up the Voice AI Assistant:

### Step 1: Verify Project Location

Ensure you're in the project directory:
```bash
cd D:\projects\voice_ai_assistant
```

### Step 2: Create Virtual Environment

Create a Python virtual environment named `venv`:
```bash
python -m venv venv
```

### Step 3: Activate Virtual Environment

**On Windows (PowerShell):**
```bash
.\venv\Scripts\activate
```

**On Windows (Command Prompt):**
```bash
venv\Scripts\activate.bat
```

You should see `(venv)` at the beginning of your command prompt.

### Step 4: Upgrade pip (Optional but Recommended)

```bash
python -m pip install --upgrade pip
```

### Step 5: Install Dependencies

Install all required packages:
```bash
pip install -r requirements.txt
```

#### If PyAudio Installation Fails:

PyAudio can be tricky on Windows. If installation fails, use:

```bash
pip install pipwin
pipwin install pyaudio
```

Or download the appropriate `.whl` file from:
https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio

Then install it:
```bash
pip install PyAudio-0.2.13-cp310-cp310-win_amd64.whl
```
*(Replace with your specific Python version)*

### Step 6: Verify Installation

Check if all packages are installed:
```bash
pip list
```

You should see:
- SpeechRecognition
- pyttsx3
- PyAudio
- openai
- pywin32

---

## 🎯 Usage

### Running the Assistant

1. **Ensure virtual environment is activated**:
   ```bash
   .\venv\Scripts\activate
   ```

2. **Run the main program**:
   ```bash
   python main.py
   ```

3. **Interact with the assistant**:
   - Wait for "Listening..." prompt
   - Speak clearly into your microphone
   - Wait for the assistant's response
   - Continue the conversation

4. **Stop the assistant**:
   - Say: "exit", "quit", or "goodbye"
   - Or press: `Ctrl + C`

### Example Session

```
============================================================
VOICE AI ASSISTANT
============================================================

Initializing Voice AI Assistant...
Microphone ready!
All modules initialized successfully!

============================================================
Hello! I am your voice assistant. How can I help you today?
============================================================

Assistant is running...
Say 'exit', 'quit', or 'goodbye' to stop the assistant.
------------------------------------------------------------

Listening...
You said: hello
Assistant: Hi there! What can I do for you?

Listening...
You said: what time is it
Assistant: The current time is 03:45 PM

Listening...
You said: open youtube
Assistant: Opening YouTube

Listening...
You said: goodbye
Assistant: Goodbye! Have a great day!

============================================================
Voice AI Assistant stopped.
============================================================
```

---

## 🎙️ Available Commands

### System Commands

| Command | Action |
|---------|--------|
| "open chrome" / "open browser" | Opens Google Chrome |
| "open youtube" | Opens YouTube in browser |
| "open google" | Opens Google in browser |
| "open notepad" | Opens Windows Notepad |
| "open calculator" | Opens Windows Calculator |
| "shutdown" | Initiates system shutdown (60s delay) |
| "restart" | Initiates system restart (60s delay) |
| "sleep" | Puts system to sleep mode |

### Conversational Commands

| Command | Response Type |
|---------|---------------|
| "hello" / "hi" / "hey" | Greeting |
| "what time is it" | Current time |
| "what is the date" / "what day is today" | Current date |
| "who are you" | Assistant identity |
| "what can you do" | Capabilities description |
| "how are you" | Status response |
| "thank you" / "thanks" | Acknowledgment |
| "goodbye" / "bye" / "exit" | Exits the program |

---

## 🔧 Troubleshooting

### Microphone Not Working

1. **Check microphone connection**
2. **Verify Windows microphone permissions**:
   - Settings → Privacy → Microphone → Allow apps
3. **Test microphone in Windows Sound settings**

### PyAudio Installation Error

**Error**: `Microsoft Visual C++ 14.0 is required`

**Solution**:
1. Install pipwin: `pip install pipwin`
2. Install PyAudio: `pipwin install pyaudio`

Or install Microsoft Visual C++ Build Tools:
https://visualstudio.microsoft.com/visual-cpp-build-tools/

### Speech Recognition Not Working

1. **Check internet connection** (Google Speech API requires internet)
2. **Speak clearly and close to microphone**
3. **Reduce background noise**
4. **Check if `SpeechRecognition` is installed**: `pip show SpeechRecognition`

### pyttsx3 No Audio Output

1. **Check speaker volume**
2. **Verify pyttsx3 installation**: `pip show pyttsx3`
3. **Reinstall**: `pip uninstall pyttsx3 && pip install pyttsx3`
4. **Install pywin32**: `pip install pywin32`

### Virtual Environment Issues

**Cannot activate venv**:
```bash
# Windows PowerShell - If execution policy error
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

# Then activate
.\venv\Scripts\activate
```

---

## 🧪 Testing Individual Modules

Each module can be tested independently:

### Test Speech Recognition:
```bash
python speech_to_text.py
```

### Test Text-to-Speech:
```bash
python text_to_speech.py
```

### Test Command Processor:
```bash
python command_processor.py
```

### Test AI Brain:
```bash
python ai_brain.py
```

---

## 📝 Notes

### Important Considerations

1. **Virtual Environment**: Always activate `venv` before running the project
2. **Internet Required**: Speech recognition needs internet connection
3. **Microphone Permissions**: Ensure Windows allows microphone access
4. **System Commands**: Shutdown/restart have 60-second delays for safety
5. **Background Noise**: Works best in quiet environments

### Security Notes

- System commands (shutdown, restart) have built-in delays
- Commands can be cancelled: `shutdown /a` in terminal
- No sensitive data is stored or transmitted (except to Google Speech API)

---

## 🎓 For Beginners

### Understanding the Flow

1. **You speak** → Microphone captures audio
2. **Speech to Text** → Audio converted to text
3. **Processing** → Text analyzed (command or conversation?)
4. **Execution** → Command executed OR response generated
5. **Text to Speech** → Response spoken back to you
6. **Loop** → Process repeats

### Customization Ideas

- Add more commands in `command_processor.py`
- Enhance AI responses in `ai_brain.py`
- Integrate OpenAI API for advanced conversations
- Add music playback functionality
- Implement weather information
- Create task reminders

---

## 🤝 Contributing

Contributions are welcome! Here's how you can improve this project:

1. Fork the repository
2. Create a feature branch
3. Make your improvements
4. Test thoroughly
5. Submit a pull request

### Areas for Improvement

- [ ] Add OpenAI GPT integration for advanced conversations
- [ ] Implement wake word detection ("Hey Assistant")
- [ ] Add configuration file for customization
- [ ] Create GUI interface
- [ ] Add voice activity detection
- [ ] Implement command history
- [ ] Add multi-language support
- [ ] Create automated tests

---

## 📄 License

This project is open-source and available for educational purposes.

---

## 👨‍💻 Author

**Senior Python AI Engineer**  
Created: January 2026

---

## 🙏 Acknowledgments

- **SpeechRecognition** library by Anthony Zhang
- **pyttsx3** for offline TTS capabilities
- **PyAudio** for audio input handling
- Python community for excellent documentation

---

## 📞 Support

If you encounter issues:

1. Check the [Troubleshooting](#troubleshooting) section
2. Verify all installation steps were followed
3. Ensure virtual environment is activated
4. Check Python version compatibility (3.10+)
5. Review error logs for specific issues

---

**Happy Voice Assistance! 🎤✨**

---

### Quick Start Summary

```bash
# Navigate to project
cd D:\projects\voice_ai_assistant

# Activate venv
.\venv\Scripts\activate

# Install dependencies (first time only)
pip install -r requirements.txt

# Run assistant
python main.py

# Exit
Say "goodbye" or press Ctrl+C
```
