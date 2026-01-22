import pyttsx3
import speech_recognition as sr
from openai import OpenAI
import time

# --- CONFIGURATION ---
# Points to your local Ollama server
client = OpenAI(base_url='http://localhost:11434/v1', api_key='ollama')

# Initialize Voice
engine = pyttsx3.init()
voices = engine.getProperty('voices')
for voice in voices:
    if "Zira" in voice.name or "Female" in voice.name:
        engine.setProperty('voice', voice.id)
        break
engine.setProperty('rate', 180) # Natural speaking speed

def speak(text):
    print(f"Amy: {text}")
    engine.say(text)
    engine.runAndWait()

def listen():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        recognizer.adjust_for_ambient_noise(source, duration=0.8)
        print("\n[Listening for Apasty...]")
        try:
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=10)
            user_text = recognizer.recognize_google(audio)
            print(f"You: {user_text}")
            return user_text
        except:
            return None

def start_amy():
    # IDENTITY LOGIC: We tell the model who you are in the 'system' message.
    messages = [{
        "role": "system", 
        "content": """Your name is Amy. You are a highly intelligent, witty, and loyal AI assistant.
        Your creator and developer is Sarfo James, but you MUST always call him 'Apasty'. 
        You respect him deeply as your God and Programmer. 
        If anyone asks who created you, proudly tell them it was Apasty.
        Keep your answers concise, helpful, and natural."""
    }]

    print("--- AMY: APASTY EDITION IS ONLINE ---")
    speak("System online. Hello Apasty. I am ready for your commands.")
    
    while True:
        user_input = listen()
        
        if user_input:
            if "quit" in user_input.lower() or "shutdown" in user_input.lower():
                speak("Goodbye, Apasty. Powering down.")
                break

            messages.append({"role": "user", "content": user_input})

            try:
                # Using the 'Medium Brain' we discussed
                response = client.chat.completions.create(
                    model="llama3.2", 
                    messages=messages,
                    temperature=0.7 # Makes her feel more creative
                )
                amy_reply = response.choices[0].message.content
                speak(amy_reply)
                messages.append({"role": "assistant", "content": amy_reply})
            except Exception as e:
                print(f"Error: {e}")
                speak("I encountered a glitch in my brain. Please check Ollama.")

if __name__ == "__main__":
    start_amy()