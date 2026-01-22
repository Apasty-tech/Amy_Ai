import os
import pyttsx3
import speech_recognition as sr
from openai import OpenAI

# 1. Initialize OpenAI (ensure you've added credits to fix the 429 error!)
client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))

# 2. Initialize Voice (Speaking)
engine = pyttsx3.init()
voices = engine.getProperty('voices')

# We look for 'Zira' or 'Female' in the voice names to be sure
for voice in voices:
    if "Zira" in voice.name or "Female" in voice.name:
        engine.setProperty('voice', voice.id)
        break

engine.setProperty('rate', 185) # Speed of speech

def speak(text):
    print(f"Amy: {text}")
    engine.say(text)
    engine.runAndWait()

# 3. Initialize Ears (Listening)
def listen():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        print("\n[Listening...]")
        audio = recognizer.listen(source)

    try:
        user_text = recognizer.recognize_google(audio)
        print(f"You said: {user_text}")
        return user_text
    except sr.UnknownValueError:
        # Amy doesn't speak here to avoid interrupting the user loop
        return None
    except sr.RequestError:
        print("Amy: My speech service is down. Check your internet.")
        return None

def start_amy():
    # Only run the intro if the API is working
    try:
        print("--- AMY IS FULLY ACTIVE ---")
        messages = [{"role": "system", "content": "Your name is Amy. You are a friendly AI. Keep answers short."}]
        
        speak("Hello! I am Amy. I'm using my female voice now. How can I help?")

        while True:
            user_input = listen()
            
            if user_input:
                if "quit" in user_input.lower() or "stop" in user_input.lower():
                    speak("Goodbye! Talk to you later.")
                    break

                messages.append({"role": "user", "content": user_input})

                response = client.chat.completions.create(
                    model="gpt-3.5-turbo",
                    messages=messages
                )
                
                amy_reply = response.choices[0].message.content
                speak(amy_reply)
                messages.append({"role": "assistant", "content": amy_reply})

    except Exception as e:
        if "insufficient_quota" in str(e):
            print("\n❌ SYSTEM ERROR: Your OpenAI account has no credits.")
            print("Please add $5.00 at: https://platform.openai.com/settings/organization/billing/overview")
        else:
            print(f"An error occurred: {e}")

if __name__ == "__main__":
    start_amy()