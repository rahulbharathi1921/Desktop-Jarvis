# 🤖 JARVIS - Cross-Platform Voice Assistant

<div align="center">

[![Python 3.7+](https://img.shields.io/badge/Python-3.7+-blue?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20macOS%20%7C%20Linux-green?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-red?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Active-brightgreen?style=for-the-badge)

**Your intelligent voice-controlled desktop companion that works everywhere!**

[🚀 Quick Start](#-quick-start) • [✨ Features](#-features) • [🎤 Commands](#-voice-commands) • [🛠️ Installation](#️-installation)

</div>

---

## ✨ Features

🎯 **Zero Configuration Required** - Works out of the box on any platform  
🌍 **True Cross-Platform** - Windows, macOS, and Linux support  
🎵 **Smart Music Player** - Finds and plays music from standard directories  
🔍 **Universal App Launcher** - Auto-detects and opens installed applications  
🌐 **Web Integration** - Search Google, YouTube, Wikipedia with voice  
🎪 **Entertainment** - Jokes, system info, time/date announcements  
🧠 **Natural Language** - Understands context and variations in commands  

## 🎤 Voice Commands

### 🌅 Wake Up Jarvis
```
"Hey Jarvis" | "Wake up" | "Jarvis" | "Power on"
```

### 🔍 Web Search
```
"Search Google for machine learning"
"YouTube artificial intelligence tutorials"  
"Wikipedia quantum computing"
"Open Gmail" | "Open ChatGPT"
```

### 📱 Launch Applications
```
"Open Chrome" | "Open Firefox" | "Open Brave"
"Open VS Code" | "Open file manager"
"Open terminal" | "Open text editor"
```

### 🎵 Media & Entertainment
```
"Play music" | "Play song"
"Tell me a joke" | "Make me laugh"
"What time is it?" | "What's the date?"
"System information"
```

### 😴 Sleep Mode
```
"Sleep" | "Go to sleep" | "Goodbye" | "Bye"
```

## 🛠️ Installation

### Prerequisites
- 🐍 Python 3.7 or higher
- 🎤 Working microphone
- 🌐 Internet connection

### Quick Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/C0de-N1nja/Voice-Desktop-Assistant.git
   cd Voice-Desktop-Assistant
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run Jarvis**
   ```bash
   python jarvis.py
   ```

That's it! No configuration files, no setup wizards, no platform-specific tweaks needed! 🎉

## 📦 Dependencies

```bash
pyttsx3==2.90          # Text-to-speech engine
SpeechRecognition==3.10.0  # Voice recognition
wikipedia==1.4.0       # Wikipedia API
pywhatkit==5.4         # YouTube integration  
pyaudio==0.2.11        # Audio processing
```

## 🏗️ Project Structure

```
jarvis-assistant/
├── 🤖 jarvis.py           # Main assistant
├── 📋 requirements.txt    # Dependencies
├── 📖 README.md          # This file
├── 📄 LICENSE            # MIT License
└── 🎵 music/             # Optional music folder
    └── (your music files)
```

## 🖥️ Platform Support

| Platform | Status | Features |
|----------|--------|----------|
| 🪟 **Windows** | ✅ Full Support | Native app detection, Windows-specific commands |
| 🍎 **macOS** | ✅ Full Support | Spotlight integration, macOS app paths |
| 🐧 **Linux** | ✅ Full Support | Desktop environment detection, package managers |

## 🎵 Music Setup

Jarvis automatically searches for music in:
- 📂 `~/Music` (Standard music directory)
- 📂 `./music` (Project music folder)  
- 📂 `./data/music` (Legacy support)

**Supported formats:** MP3, WAV, FLAC, M4A, OGG, WMA, AAC

## 🔧 Smart Features

### 🎯 Auto-Detection
- **Applications**: Automatically finds installed browsers, editors, terminals
- **Music**: Searches standard music directories across platforms  
- **System**: Adapts commands based on your operating system

### 🧠 Natural Language
- Understands command variations: "play music" = "play song" = "music"
- Context-aware responses based on conversation flow
- Graceful error handling with helpful suggestions

### 🛡️ Cross-Platform Compatibility
```python
# Windows
os.startfile(app_path)

# macOS  
subprocess.Popen(["open", app_path])

# Linux
subprocess.Popen(["xdg-open", app_path])
```

## 🎪 Fun Commands to Try

```bash
# Entertainment
"Tell me a joke"
"What's my system information?"

# Productivity  
"Open file manager"
"Search Google for Python tutorials"
"Open terminal"

# Quick Access
"Open Gmail"
"YouTube music videos"
"Wikipedia artificial intelligence"
```

## 🐛 Troubleshooting

### 🎤 Microphone Issues
```bash
# Test microphone access
python -c "import speech_recognition as sr; print('Mic access:', sr.Microphone.list_microphone_names())"
```

### 🔊 Audio Issues (Linux)
```bash
sudo apt-get install espeak espeak-data libespeak1 libespeak-dev
sudo apt-get install python3-pyaudio portaudio19-dev
```

### 🍎 macOS Setup
```bash
brew install portaudio
pip install pyaudio
```


## 📜 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.