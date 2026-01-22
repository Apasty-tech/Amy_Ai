import tkinter as tk
from tkinter import scrolledtext
import pyttsx3
import threading
import datetime
from openai import OpenAI
import speech_recognition as sr
from duckduckgo_search import DDGS

# --- SETUP ---
client = OpenAI(base_url='http://localhost:11434/v1', api_key='ollama')
engine = pyttsx3.init()
recognizer = sr.Recognizer()
mic = sr.Microphone()

def speak(text):
    engine.say(text)
    engine.runAndWait()

def search_the_web(query):
    try:
        results = DDGS().text(query, max_results=3)
        combined = ""
        for r in results:
            combined += f"\nTitle: {r['title']}\nFact: {r['body']}\n"
        return combined
    except:
        return "No live data found."

class AmyGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("AMY AI - BOSS APASTY EDITION")
        self.root.geometry("500x650")
        self.root.configure(bg="#121212")

        self.label = tk.Label(root, text="AMY: SYSTEM ACTIVE", font=("Courier", 14, "bold"), bg="#121212", fg="#00ffcc")
        self.label.pack(pady=10)

        self.chat_display = scrolledtext.ScrolledText(root, wrap=tk.WORD, state='disabled', bg="#1e1e1e", fg="white", font=("Arial", 10))
        self.chat_display.pack(padx=20, pady=10, fill=tk.BOTH, expand=True)

        self.entry_box = tk.Entry(root, bg="#2d2d2d", fg="white", font=("Arial", 12))
        self.entry_box.pack(padx=20, pady=5, fill=tk.X)
        self.entry_box.bind("<Return>", self.process_input)

        self.btn_frame = tk.Frame(root, bg="#121212")
        self.btn_frame.pack(pady=10)

        self.send_btn = tk.Button(self.btn_frame, text="SEND", command=self.process_input, bg="#008cba", fg="white", width=12)
        self.send_btn.grid(row=0, column=0, padx=5)

        self.mic_btn = tk.Button(self.btn_frame, text="🎤 SPEAK", command=self.listen_voice, bg="#f44336", fg="white", width=12)
        self.mic_btn.grid(row=0, column=1, padx=5)

        self.append_chat("Amy: Online. I know who you are, Boss Apasty. What shall we build today?")

    def append_chat(self, message):
        self.chat_display.configure(state='normal')
        self.chat_display.insert(tk.END, message + "\n\n")
        self.chat_display.configure(state='disabled')
        self.chat_display.see(tk.END)

    def process_input(self, event=None):
        user_text = self.entry_box.get()
        if user_text:
            self.entry_box.delete(0, tk.END)
            self.append_chat(f"Apasty: {user_text}")
            threading.Thread(target=self.get_ai_response, args=(user_text,), daemon=True).start()

    def listen_voice(self):
        def voice_thread():
            with mic as source:
                self.label.config(text="LISTENING...", fg="#ff9800")
                recognizer.adjust_for_ambient_noise(source)
                try:
                    audio = recognizer.listen(source, timeout=4)
                    text = recognizer.recognize_google(audio)
                    self.root.after(0, self.append_chat, f"Apasty: {text}")
                    self.get_ai_response(text)
                except:
                    self.root.after(0, self.append_chat, "Amy: I didn't catch that.")
                self.label.config(text="AMY: SYSTEM ACTIVE", fg="#00ffcc")
        threading.Thread(target=voice_thread, daemon=True).start()

    def get_ai_response(self, text):
        # 1. SET THE TIME AND DATE
        now = datetime.datetime.now()
        current_time = now.strftime("%H:%M:%S")
        current_date = now.strftime("%B %d, %Y")
        
        # 2. THE CREATOR FACTS (To prevent 'private citizen' errors)
        CREATOR_INFO = (
            "Boss Apasty is a brilliant developer from Ghana who created Amy AI. "
            "He is a leader in technology and your respected Boss."
        )

        # 3. INTERNET LOGIC
        search_data = ""
        web_keywords = ["news", "latest", "price", "today", "weather", "who is"]
        
        if any(w in text.lower() for w in web_keywords):
            self.root.after(0, self.append_chat, "Amy: 🌐 Accessing 2025 live data...")
            search_data = search_the_web(text)

        try:
            # 4. THE COMPLETE BRAIN PROMPT
            prompt = (
                f"Your name is Amy. You were created by Boss Apasty.\n"
                f"Creator Info: {CREATOR_INFO}\n"
                f"The current time is {current_time} and date is {current_date}.\n"
                f"Web Results: {search_data}\n"
                f"User asked: {text}\n"
                "INSTRUCTION: Use the web data and Creator Info to answer. Be loyal, smart, and brief."
            )

            response = client.chat.completions.create(
                model="llama3.2",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.2
            )
            reply = response.choices[0].message.content
            self.root.after(0, self.append_chat, f"Amy: {reply}")
            speak(reply)
        except:
            self.root.after(0, self.append_chat, "Amy: Error connecting to brain.")

if __name__ == "__main__":
    root = tk.Tk()
    app = AmyGUI(root)
    root.mainloop()