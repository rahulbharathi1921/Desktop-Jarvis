import speech_recognition as sr
import pywhatkit
import pyttsx3
import threading
import time

class MusicBot:
    def __init__(self, bot_name="Jarvis"):
        self.bot_name = bot_name
        # Initialize text-to-speech
        self.engine = pyttsx3.init()
        self.engine.setProperty('rate', 150)
        self.engine.setProperty('volume', 0.9)
        
        # Initialize speech recognition
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        
        # Adjust for ambient noise
        with self.microphone as source:
            print("Adjusting for ambient noise...")
            self.recognizer.adjust_for_ambient_noise(source, duration=1)
    
    def speak(self, text):
        """Convert text to speech"""
        print(f"{self.bot_name}: {text}")
        self.engine.say(text)
        self.engine.runAndWait()
    
    def listen(self):
        """Listen for voice commands"""
        with self.microphone as source:
            print("Listening...")
            try:
                audio = self.recognizer.listen(source, timeout=5, phrase_time_limit=5)
                command = self.recognizer.recognize_google(audio).lower()
                print(f"You said: {command}")
                return command
            except sr.WaitTimeoutError:
                return ""
            except sr.UnknownValueError:
                return ""
            except sr.RequestError:
                self.speak("Sorry, I'm having trouble connecting to the speech service")
                return ""
    
    def play_song(self, song_name):
        """Play a song on YouTube"""
        self.speak(f"Playing {song_name} on YouTube")
        try:
            # This opens YouTube and plays the song
            pywhatkit.playonyt(song_name)
            return True
        except Exception as e:
            self.speak(f"Sorry, I couldn't play {song_name}")
            print(f"Error: {e}")
            return False
    
    def process_command(self, command):
        """Process the voice command"""
        if not command:
            return
        
        # Check for wake word
        if self.bot_name.lower() in command:
            # Remove wake word from command
            command = command.replace(self.bot_name.lower(), "").strip()
            
            # Check for play command
            if command.startswith("play"):
                song = command.replace("play", "").strip()
                if song:
                    self.play_song(song)
                else:
                    self.speak("What song would you like me to play?")
            elif "stop" in command or "exit" in command:
                self.speak("Goodbye!")
                return False
            else:
                self.speak("You can say 'play [song name]' to play music")
        
        return True
    
    def run(self):
        """Main loop"""
        self.speak(f"Hello, I'm {self.bot_name}. You can say '{self.bot_name} play [song name]' to play music")
        
        running = True
        while running:
            command = self.listen()
            running = self.process_command(command)
            
            if not running:
                break
            
            time.sleep(0.5)

if __name__ == "__main__":
    bot = MusicBot(bot_name="Jarvis")  # Change the wake word here
    bot.run()