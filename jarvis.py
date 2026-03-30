import pyttsx3
import speech_recognition as sr
import datetime
import wikipedia
import webbrowser
import os
import random
import pywhatkit
import platform
import logging
import threading
import time
import subprocess
import shutil
from pathlib import Path
from typing import Dict, List, Optional

class JarvisAssistant:
    def __init__(self):
        self.setup_logging()
        self.engine = self.initialize_tts()
        self.system_os = platform.system().lower()
        self.is_listening = False
        self.conversation_active = False
        
        # Auto-detect system applications
        self.available_apps = self.detect_system_applications()
        
        # Default settings
        self.music_extensions = ['.mp3', '.wav', '.flac', '.m4a', '.ogg', '.wma', '.aac']
        self.wake_words = ["wake up", "hey jarvis", "jarvis", "power on"]
        self.sleep_words = ["sleep", "go to sleep", "goodbye", "bye", "stop listening"]
        
        self.logger.info(f"Jarvis initialized on {platform.system()}")
        
    def setup_logging(self):
        """Setup simple logging"""
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s',
            handlers=[logging.StreamHandler()]
        )
        self.logger = logging.getLogger('Jarvis')
    
    def initialize_tts(self) -> Optional[pyttsx3.Engine]:
        """Initialize cross-platform text-to-speech engine"""
        try:
            engine = pyttsx3.init()
            
            # Set speech rate
            engine.setProperty("rate", 170)
            
            # Try to set a good voice
            voices = engine.getProperty("voices")
            if voices:
                # Prefer female voice if available, otherwise use first available
                for voice in voices:
                    if "female" in voice.name.lower() or "woman" in voice.name.lower():
                        engine.setProperty("voice", voice.id)
                        break
                else:
                    engine.setProperty("voice", voices[0].id)
            
            return engine
        except Exception as e:
            self.logger.error(f"TTS initialization failed: {e}")
            print("Warning: TTS engine could not be initialized. Using text-only mode.")
            return None

    def speak(self, text: str):
        """Cross-platform text-to-speech"""
        if self.engine:
            try:
                def speak_thread():
                    self.engine.say(text)
                    self.engine.runAndWait()
                
                thread = threading.Thread(target=speak_thread)
                thread.daemon = True
                thread.start()
                thread.join(timeout=10)
                
            except Exception as e:
                self.logger.error(f"Speech error: {e}")
                print(f"Jarvis: {text}")
        else:
            print(f"Jarvis: {text}")
    
    def detect_system_applications(self) -> Dict[str, str]:
        """Auto-detect available applications across platforms"""
        apps = {}
        
        # Define common applications with their executable names
        app_definitions = {
            "code": ["code", "Code"],
            "vscode": ["code", "Code"],
            "chrome": ["google-chrome", "chrome", "Google Chrome"],
            "firefox": ["firefox", "Firefox"],
            "brave": ["brave-browser", "brave", "Brave Browser"],
            "notepad": ["notepad", "gedit", "TextEdit"],
            "calculator": ["calc", "gnome-calculator", "Calculator"],
            "terminal": ["cmd", "gnome-terminal", "Terminal"],
            "file_manager": ["explorer", "nautilus", "Finder"]
        }
        
        for app_name, executables in app_definitions.items():
            found_path = self.find_executable(executables)
            if found_path:
                apps[app_name] = found_path
                self.logger.info(f"Found {app_name}: {found_path}")
        
        return apps
    
    def find_executable(self, executable_names: List[str]) -> Optional[str]:
        """Find executable in system PATH"""
        for exe_name in executable_names:
            path = shutil.which(exe_name)
            if path:
                return path
        
        # For macOS, check Applications folder
        if self.system_os == "darwin":
            for exe_name in executable_names:
                app_path = Path(f"/Applications/{exe_name}.app")
                if app_path.exists():
                    return str(app_path)
        
        return None
    
    def wish_me(self):
        """Greet user based on time"""
        hour = datetime.datetime.now().hour
        
        if 0 <= hour < 12:
            greeting = "Good Morning"
        elif 12 <= hour < 18:
            greeting = "Good Afternoon"
        else:
            greeting = "Good Evening"
        
        self.speak(f"{greeting}! I'm Jarvis, your cross-platform assistant. How can I help you?")

    def open_application(self, app_name: str) -> bool:
        """Open application using cross-platform methods"""
        app_name_lower = app_name.lower()
        
        # Check if we have this app detected
        if app_name_lower in self.available_apps:
            app_path = self.available_apps[app_name_lower]
            
            try:
                if self.system_os == "windows":
                    # Use cmd /c to properly handle Windows executables
                        if app_path.endswith('.exe'):
                            subprocess.Popen([app_path], creationflags=subprocess.CREATE_NO_WINDOW if hasattr(subprocess, 'CREATE_NO_WINDOW') else 0)
                        else:
                            os.startfile(app_path)
                elif self.system_os == "darwin":  # macOS
                    if app_path.endswith('.app'):
                        subprocess.Popen(["open", app_path])
                    else:
                        subprocess.Popen([app_path])
                else:  # Linux
                    subprocess.Popen([app_path])
                
                self.speak(f"Opening {app_name}")
                return True
                
            except Exception as e:
                self.logger.error(f"Failed to open {app_name}: {e}")
        
        # Fallback: try common command patterns
        fallback_commands = {
            "browser": self.open_default_browser,
            "file_manager": self.open_file_manager,
            "terminal": self.open_terminal,
            "text_editor": self.open_text_editor
        }
        
        if app_name_lower in fallback_commands:
            return fallback_commands[app_name_lower]()
        
        self.speak(f"Sorry, I couldn't find {app_name} on your system")
        return False
    
    def open_default_browser(self) -> bool:
        """Open default web browser"""
        try:
            webbrowser.open("about:blank")
            self.speak("Opening default browser")
            return True
        except Exception as e:
            self.logger.error(f"Failed to open browser: {e}")
            return False
    
    def open_file_manager(self) -> bool:
        """Open system file manager"""
        try:
            if self.system_os == "windows":
                subprocess.Popen(["explorer"])
            elif self.system_os == "darwin":
                subprocess.Popen(["open", str(Path.home())])
            else:  # Linux
                subprocess.Popen(["xdg-open", str(Path.home())])
            
            self.speak("Opening file manager")
            return True
        except Exception as e:
            self.logger.error(f"Failed to open file manager: {e}")
            return False
    
    def open_terminal(self) -> bool:
        """Open system terminal"""
        try:
            if self.system_os == "windows":
                subprocess.Popen(["cmd"])
            elif self.system_os == "darwin":
                subprocess.Popen(["open", "-a", "Terminal"])
            else:  # Linux
                # Try different terminal emulators
                terminals = ["gnome-terminal", "konsole", "xterm", "x-terminal-emulator"]
                for term in terminals:
                    if shutil.which(term):
                        subprocess.Popen([term])
                        break
            
            self.speak("Opening terminal")
            return True
        except Exception as e:
            self.logger.error(f"Failed to open terminal: {e}")
            return False
    
    def open_text_editor(self) -> bool:
        """Open default text editor"""
        try:
            if self.system_os == "windows":
                subprocess.Popen(["notepad"])
            elif self.system_os == "darwin":
                subprocess.Popen(["open", "-a", "TextEdit"])
            else:  # Linux
                editors = ["gedit", "kate", "mousepad", "nano"]
                for editor in editors:
                    if shutil.which(editor):
                        subprocess.Popen([editor])
                        break
            
            self.speak("Opening text editor")
            return True
        except Exception as e:
            self.logger.error(f"Failed to open text editor: {e}")
            return False

    def search_web(self, query: str, platform: str = "google"):
        """Universal web search function"""
        # Clean the query
        search_terms = self.clean_search_query(query, [
            "jarvis", "search", "from", "on", "google", "youtube", 
            "wikipedia", "tell me", "about", "find"
        ])
        
        if not search_terms.strip():
            self.speak("What would you like me to search for?")
            return
        
        try:
            if platform == "youtube":
                self.speak(f"Searching YouTube for {search_terms}")
                pywhatkit.playonyt(search_terms)
                
            elif platform == "google":
                self.speak(f"Searching Google for {search_terms}")
                search_url = f"https://www.google.com/search?q={search_terms.replace(' ', '+')}"
                webbrowser.open(search_url)
                
                # Try to get Wikipedia summary as additional info
                try:
                    summary = wikipedia.summary(search_terms, sentences=2)
                    self.speak("Here's what I found:")
                    self.speak(summary)
                except:
                    self.speak("Search results opened in your browser")
                    
            elif platform == "wikipedia":
                self.speak(f"Searching Wikipedia for {search_terms}")
                try:
                    summary = wikipedia.summary(search_terms, sentences=3)
                    self.speak("According to Wikipedia:")
                    self.speak(summary)
                except wikipedia.exceptions.DisambiguationError as e:
                    # Use first disambiguation option
                    summary = wikipedia.summary(e.options[0], sentences=2)
                    self.speak(f"Found information about {e.options[0]}:")
                    self.speak(summary)
                except:
                    self.speak("Sorry, couldn't find that on Wikipedia")
                    
        except Exception as e:
            self.logger.error(f"Search error for {platform}: {e}")
            self.speak(f"Sorry, I couldn't search {platform} right now")

    def clean_search_query(self, query: str, remove_words: List[str]) -> str:
        """Clean search query by removing command words"""
        query_lower = query.lower()
        for word in remove_words:
            query_lower = query_lower.replace(word.lower(), "")
        return query_lower.strip()

    def play_music(self):
        """Play music from common music directories"""
        # Common music directories across platforms
        music_dirs = [
            Path.home() / "Music",
            Path.home() / "music", 
            Path("./music"),
            Path("./data/music"),
        ]
        
        # Add Linux-specific path if applicable
        if self.system_os == "linux":
            user = os.getenv("USER", "")
            if user:
                music_dirs.append(Path(f"/home/{user}/Music"))
        
        # Find music files
        songs = []
        for music_dir in music_dirs:
            if music_dir.exists():
                for ext in self.music_extensions:
                    songs.extend(list(music_dir.rglob(f"*{ext}")))
        
        if songs:
            song = random.choice(songs)
            song_name = song.stem
            
            self.speak(f"Playing {song_name}")
            print(f"♪ Now playing: {song_name}")
            
            try:
                # Cross-platform file opening
                if self.system_os == "windows":
                    os.startfile(str(song))
                elif self.system_os == "darwin":
                    subprocess.Popen(["open", str(song)])
                else:  # Linux
                    subprocess.Popen(["xdg-open", str(song)])
                    
            except Exception as e:
                self.logger.error(f"Failed to play music: {e}")
                self.speak("Sorry, couldn't play the music file")
        else:
            self.speak("No music files found in common music directories")

    def get_time_date(self, request_type: str = "time"):
        """Get current time or date"""
        now = datetime.datetime.now()
        
        if request_type == "time":
            time_str = now.strftime("%I:%M %p")
            self.speak(f"The time is {time_str}")
            print(f"🕐 Current time: {time_str}")
        else:  # date
            date_str = now.strftime("%A, %B %d, %Y")
            self.speak(f"Today is {date_str}")
            print(f"📅 Current date: {date_str}")

    def tell_joke(self):
        """Tell a random programming/tech joke"""
        jokes = [
            "Why don't programmers like nature? It has too many bugs!",
            "How many programmers does it take to change a light bulb? None, that's a hardware problem!",
            "Why did the programmer quit his job? He didn't get arrays!",
            "What's a computer's favorite beat? An algo-rhythm!",
            "Why do Java developers wear glasses? Because they can't C sharp!",
            "How do you comfort a JavaScript bug? You console it!",
            "Why did the developer go broke? Because he used up all his cache!",
            "What do you call a programmer from Finland? Nerdic!"
        ]
        
        joke = random.choice(jokes)
        self.speak(joke)
        print(f"😄 {joke}")

    def system_info(self):
        """Get basic system information"""
        system = platform.system()
        release = platform.release()
        machine = platform.machine()
        processor = platform.processor()
        
        info = f"You're running {system} {release} on {machine} architecture"
        self.speak(info)
        print(f"💻 System: {system} {release}")
        print(f"🔧 Architecture: {machine}")

    def take_command(self) -> str:
        """Cross-platform voice recognition"""
        r = sr.Recognizer()
        
        # Reasonable default settings
        r.pause_threshold = 1
        r.energy_threshold = 200
        
        try:
            with sr.Microphone() as source:
                status = "Listening..." if self.conversation_active else "Say a wake word..."
                print(f"🎤 {status}")
                
                self.is_listening = True
                
                try:
                    if not self.conversation_active:
                        r.adjust_for_ambient_noise(source, duration=0.5)
                    
                    audio = r.listen(source, timeout=5, phrase_time_limit=5)
                    self.is_listening = False
                    
                except sr.WaitTimeoutError:
                    self.is_listening = False
                    return "none"
                except Exception as e:
                    self.logger.error(f"Microphone error: {e}")
                    self.is_listening = False
                    return "none"

            try:
                print("🔍 Recognizing...")
                query = r.recognize_google(audio, language="en-US")
                print(f"👤 You said: {query}")
                return query
                
            except sr.UnknownValueError:
                if self.conversation_active:
                    print("❓ Sorry, I didn't understand that")
                return "none"
            except sr.RequestError as e:
                self.logger.error(f"Speech service error: {e}")
                print("🔌 Speech recognition service unavailable")
                return "none"
                
        except OSError as e:
            self.logger.error(f"Microphone access error: {e}")
            print("🎤 Error: Could not access microphone. Please check permissions.")
            return "none"
        except Exception as e:
            self.logger.error(f"Unexpected error in take_command: {e}")
            return "none"

    def process_command(self, query: str) -> bool:
        """Process voice commands and return whether to continue conversation"""
        query_lower = query.lower()
        
        # Basic conversations
        if any(phrase in query_lower for phrase in ["how are you", "how r you", "how do you do"]):
            responses = ["I'm doing great, thank you!", "Excellent! How are you?", "I'm fantastic! Ready to help!"]
            self.speak(random.choice(responses))
        
        elif any(phrase in query_lower for phrase in ["fine", "good", "great", "excellent", "wonderful"]):
            self.speak("That's wonderful to hear!")
        
        elif any(phrase in query_lower for phrase in ["who are you", "what are you", "introduce yourself"]):
            self.speak("I'm Jarvis, your cross-platform voice assistant. I can search the web, play music, open applications, and help with various tasks!")
        
        elif any(phrase in query_lower for phrase in ["thank you", "thanks", "thank u"]):
            responses = ["You're welcome!", "My pleasure!", "Happy to help!", "Anytime!"]
            self.speak(random.choice(responses))
        
        # Web searches
        elif "youtube" in query_lower:
            self.search_web(query, "youtube")
        
        elif "google" in query_lower or "search" in query_lower:
            self.search_web(query, "google")
        
        elif "wikipedia" in query_lower:
            self.search_web(query, "wikipedia")
        
        # Quick web access
        elif any(phrase in query_lower for phrase in ["open gmail", "gmail", "email"]):
            webbrowser.open("https://gmail.com")
            self.speak("Opening Gmail")
        
        elif any(phrase in query_lower for phrase in ["chatgpt", "chat gpt", "open gpt"]):
            webbrowser.open("https://chatgpt.com")
            self.speak("Opening ChatGPT")
        
        # Applications
        elif any(phrase in query_lower for phrase in ["visual studio code", "vs code", "vscode", "code editor"]):
            self.open_application("code")
        
        elif any(phrase in query_lower for phrase in ["chrome", "google chrome"]):
            self.open_application("chrome")
        
        elif any(phrase in query_lower for phrase in ["firefox", "mozilla"]):
            self.open_application("firefox")
        
        elif any(phrase in query_lower for phrase in ["brave", "brave browser"]):
            self.open_application("brave")
        
        elif any(phrase in query_lower for phrase in ["browser", "web browser"]):
            self.open_application("browser")
        
        elif any(phrase in query_lower for phrase in ["file manager", "files", "explorer", "finder"]):
            self.open_application("file_manager")
        
        elif any(phrase in query_lower for phrase in ["terminal", "command prompt", "cmd"]):
            self.open_application("terminal")
        
        elif any(phrase in query_lower for phrase in ["text editor", "notepad", "editor"]):
            self.open_application("text_editor")
        
        # Media and information
        elif any(phrase in query_lower for phrase in ["play music", "music", "song", "play song"]):
            self.play_music()
        
        elif any(phrase in query_lower for phrase in ["time", "what time", "current time"]):
            self.get_time_date("time")
        
        elif any(phrase in query_lower for phrase in ["date", "what date", "today", "current date"]):
            self.get_time_date("date")
        
        elif any(phrase in query_lower for phrase in ["system info", "computer info", "system information"]):
            self.system_info()
        
        # Entertainment
        elif any(phrase in query_lower for phrase in ["joke", "tell joke", "funny", "make me laugh"]):
            self.tell_joke()
        
        # Sleep/exit commands
        elif any(phrase in query_lower for phrase in self.sleep_words):
            self.speak("Going to sleep. Say a wake word to reactivate me!")
            return False
        
        else:
            # Handle unknown commands gracefully
            helpful_responses = [
                "I'm not sure about that. Try asking me to search something, play music, or open an application.",
                "I didn't understand that command. I can search the web, open apps, play music, and more!",
                "Could you try rephrasing that? I can help with searches, applications, music, and information."
            ]
            self.speak(random.choice(helpful_responses))
        
        return True

    def run(self):
        """Main application loop"""
        print("\n" + "="*60)
        print("🤖 JARVIS - Cross-Platform Voice Assistant")
        print("="*60)
        print(f"🖥️  Platform: {platform.system()} {platform.release()}")
        print(f"🎯 Wake words: {', '.join(self.wake_words)}")
        print(f"😴 Sleep words: {', '.join(self.sleep_words)}")
        print(f"📱 Available apps: {len(self.available_apps)}")
        print("="*60)
        print("💡 Say a wake word to start!")
        
        while True:
            try:
                query = self.take_command().lower()
                
                if query == "none":
                    continue
                
                if not self.conversation_active:
                    # Check for wake words
                    if any(wake_word in query for wake_word in self.wake_words):
                        self.conversation_active = True
                        self.wish_me()
                else:
                    # Process commands in conversation mode
                    continue_conversation = self.process_command(query)
                    if not continue_conversation:
                        self.conversation_active = False
                        print("😴 Jarvis is now sleeping...")
                        
            except KeyboardInterrupt:
                print("\n👋 Goodbye! Jarvis signing off.")
                self.speak("Goodbye!")
                break
            except Exception as e:
                self.logger.error(f"Unexpected error: {e}")
                print(f"⚠️  Error: {e}")
                time.sleep(1)

if __name__ == "__main__":
    print("🚀 Starting Jarvis...")
    try:
        jarvis = JarvisAssistant()
        jarvis.run()
    except KeyboardInterrupt:
        print("\n👋 Jarvis stopped by user")
    except Exception as e:
        print(f"❌ Critical error: {e}")
        input("Press Enter to exit...")