import pyttsx3
import speech_recognition as sr
from openai import OpenAI
import os

# --- CONFIGURATION ---
client = OpenAI(base_url='http://localhost:11434/v1', api_key='ollama')
engine = pyttsx3.init()
recognizer = sr.Recognizer()
mic = sr.Microphone()

def speak(text):
    print(f"Amy: {text}")
    engine.say(text)
    engine.runAndWait()

def listen():
    with mic as source:
        print("\n[Listening for 'Amy' or commands...]")
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        audio = recognizer.listen(source)
    try:
        text = recognizer.recognize_google(audio)
        return text.lower()
    except:
        return ""

def start_amy():
    speak("System active. I am listening for you, Apasty.")
    
    while True:
        user_input = listen()
        
        if user_input:
            print(f"You said: {user_input}")
            
            # Wake word logic
            if "amy" in user_input or "hey" in user_input:
                if "quit" in user_input:
                    speak("Powering down. Goodbye Apasty.")
                    break
                
                # Amy responds to her name
                response = client.chat.completions.create(
                    model="llama3.2", 
                    messages=[{"role": "user", "content": user_input}]
                )
                speak(response.choices[0].message.content)

if __name__ == "__main__":
    start_amy()