import pyttsx3
import speech_recognition as sr
import json

class VoiceAssistant:
    def __init__(self):
        self.tts_engine = pyttsx3.init()
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        
        # Configure TTS
        self.tts_engine.setProperty('rate', 150)
        self.tts_engine.setProperty('volume', 0.9)
    
    def speak(self, text):
        """Convert text to speech"""
        print(f"Assistant: {text}")
        self.tts_engine.say(text)
        self.tts_engine.runAndWait()
    
    def listen(self):
        """Listen for voice input"""
        try:
            with self.microphone as source:
                print("Listening...")
                self.recognizer.adjust_for_ambient_noise(source)
                audio = self.recognizer.listen(source, timeout=5)
            
            text = self.recognizer.recognize_google(audio)
            print(f"You said: {text}")
            return text.lower()
        
        except sr.UnknownValueError:
            self.speak("Sorry, I didn't understand that.")
            return None
        except sr.RequestError:
            self.speak("Sorry, there was an error with the speech service.")
            return None
        except sr.WaitTimeoutError:
            self.speak("I didn't hear anything.")
            return None
    
    def read_recipe_instructions(self, recipe):
        """Read recipe instructions aloud"""
        self.speak(f"Let's cook {recipe['name']}!")
        self.speak(f"This recipe takes {recipe['prep_time'] + recipe['cook_time']} minutes total.")
        
        self.speak("Here are the ingredients you'll need:")
        for ingredient in recipe['ingredients']:
            self.speak(ingredient)
        
        self.speak("Now let's start cooking. Say 'next' for the next step, or 'repeat' to hear the current step again.")
        
        for i, instruction in enumerate(recipe['instructions'], 1):
            self.speak(f"Step {i}: {instruction}")
            
            while True:
                command = self.listen()
                if command:
                    if 'next' in command:
                        break
                    elif 'repeat' in command:
                        self.speak(f"Step {i}: {instruction}")
                    elif 'stop' in command or 'quit' in command:
                        self.speak("Cooking session ended. Enjoy your meal!")
                        return
        
        self.speak("Recipe complete! Enjoy your delicious meal!")

# Example usage
if __name__ == "__main__":
    assistant = VoiceAssistant()
    
    # Sample recipe for testing
    sample_recipe = {
        "name": "Spaghetti Carbonara",
        "prep_time": 15,
        "cook_time": 20,
        "ingredients": ["spaghetti", "eggs", "bacon", "parmesan cheese"],
        "instructions": [
            "Boil spaghetti in salted water until al dente",
            "Cook bacon until crispy",
            "Whisk eggs with parmesan cheese",
            "Toss hot pasta with bacon and egg mixture"
        ]
    }
    
    assistant.read_recipe_instructions(sample_recipe)