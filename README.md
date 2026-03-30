# 🎙️ Jarvis Voice Assistant

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.7+-blue?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Platform-Windows%20%7C%20macOS%20%7C%20Linux-green?style=for-the-badge" alt="Platform">
  <img src="https://img.shields.io/badge/License-MIT-red?style=for-the-badge" alt="License">
  <img src="https://img.shields.io/badge/Version-2.0-brightgreen?style=for-the-badge" alt="Version">
</p>

> A powerful, cross-platform voice-controlled desktop assistant powered by Python. Just say the word and Jarvis will handle the rest!

## 🌟 Features

| Feature | Description |
|---------|-------------|
| 🎤 **Voice Recognition** | Natural language voice commands with wake-word activation |
| 🔊 **Text-to-Speech** | Responsive voice feedback using pyttsx3 |
| 🌐 **Web Integration** | Search Google, YouTube, and Wikipedia with voice |
| 📱 **App Launcher** | Auto-detects and opens installed applications |
| 🎵 **Music Player** | Plays music from your local music directories |
| 😄 **Entertainment** | Tells jokes, provides system info, time & date |
| 🌍 **Cross-Platform** | Works seamlessly on Windows, macOS, and Linux |

## 🚀 Quick Start

### Prerequisites

- **Python 3.7+** - [Download Python](https://www.python.org/downloads/)
- **Microphone** - Working microphone for voice input
- **Internet Connection** - Required for voice recognition and web search

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/C0de-N1nja/Jarvis-Voice-Assistant.git
   cd Jarvis-Voice-Assistant
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the assistant**
   ```bash
   python jarvis.py
   ```

That's it! 🎉 Jarvis is ready to assist you.

## 📖 Voice Commands

### Wake Up
```
"Hey Jarvis" | "Wake up" | "Jarvis" | "Power on"
```

### Web Search
```
"Search Google for [query]"
"YouTube [topic] videos"
"Wikipedia [topic]"
"Open Gmail" | "Open ChatGPT"
```

### Applications
```
"Open Chrome" | "Open Firefox" | "Open Brave"
"Open VS Code" | "Open file manager"
"Open terminal" | "Open text editor"
```

### Media & Info
```
"Play music" | "Play song"
"Tell me a joke"
"What time is it?" | "What's the date?"
"System information"
```

### Sleep Mode
```
"Sleep" | "Goodbye" | "Bye"
```

## 📦 Dependencies

```
pyttsx3==2.90           # Text-to-speech engine
SpeechRecognition==3.10.0  # Voice recognition
wikipedia==1.4.0       # Wikipedia API
pywhatkit==5.4         # YouTube & web automation
pyaudio==0.2.11        # Audio input/output
```

## 🏗️ Project Structure

```
jarvis-voice-assistant/
├── 🤖 jarvis.py           # Main voice assistant (full-featured)
├── 🎵 music_bot.py        # Standalone music bot
├── 📋 requirements.txt    # Python dependencies
├── 📖 README.md          # This file
├── 📄 LICENSE            # MIT License
└── 🎶 music/             # Add your music files here
```

## 💻 Platform-Specific Setup

### Windows
```bash
# No additional setup required!
python jarvis.py
```

### macOS
```bash
# Install portaudio if needed
brew install portaudio
pip install pyaudio

# Grant microphone permission in System Preferences > Security & Privacy
python jarvis.py
```

### Linux (Ubuntu/Debian)
```bash
# Install audio dependencies
sudo apt-get update
sudo apt-get install espeak espeak-data libespeak1 libespeak-dev
sudo apt-get install python3-pyaudio portaudio19-dev

python jarvis.py
```

## 🎵 Music Setup

Jarvis automatically searches for music in:
- `~/Music` (Standard music directory)
- `./music` (Project music folder)

**Supported formats:** MP3, WAV, FLAC, M4A, OGG, WMA, AAC

## 🔧 Configuration

### Custom Wake Words

Edit `jarvis.py` to modify wake words:

```python
self.wake_words = ["wake up", "hey jarvis", "jarvis", "power on"]
```

### Adjust Voice Settings

```python
# In jarvis.py - adjust speech rate
engine.setProperty("rate", 170)  # Default: 170 words per minute
```

## 🐛 Troubleshooting

### Microphone Not Detected
```bash
python -c "import speech_recognition as sr; print(sr.Microphone.list_microphone_names())"
```

### Speech Recognition Not Working
- Check your internet connection
- Ensure microphone is not muted
- Try adjusting the energy threshold in settings

### Audio Playback Issues
- Install appropriate codecs for your OS
- Check system volume settings

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## ⭐ Show Your Support

If you find this project useful, please give it a star on GitHub!

---

<p align="center">
  Made with ❤️ by <a href="https://github.com/C0de-N1nja">C0de-N1nja</a>
</p>
