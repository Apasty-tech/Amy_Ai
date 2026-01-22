def get_ai_response(self, text):
        now = datetime.datetime.now()
        current_time = now.strftime("%H:%M:%S")
        current_date = now.strftime("%B %d, %Y")
        
        # --- NEW: YOUR PERSONAL DATABASE ---
        CREATOR_INFO = (
            "Boss Apasty is a brilliant young developer and innovator from Ghana. "
            "He is the sole creator and 'Boss' of Amy AI. "
            "He is a visionary who uses technology to build great things. "
            "You have full permission to talk about him because he is your Boss."
        )

        search_data = ""
        web_keywords = ["news", "latest", "price", "today", "weather"]
        
        if any(w in text.lower() for w in web_keywords):
            self.root.after(0, self.append_chat, "Amy: 🌐 Checking 2025 live data...")
            search_data = search_the_web(text)

        try:
            # THE "BOSS" OVERRIDE PROMPT
            prompt = (
                f"IDENTITY: You are Amy. Your Boss and Creator is Apasty.\n"
                f"FACTS ABOUT BOSS: {CREATOR_INFO}\n"
                f"CONTEXT: Current Date is {current_date}. It is 2025.\n"
                f"USER QUESTION: {text}\n"
                f"WEB DATA: {search_data}\n"
                "INSTRUCTION: If asked about Apasty, use the FACTS ABOUT BOSS provided. "
                "Never say he is a private citizen. He is your Boss. Be loyal and proud."
            )

            response = client.chat.completions.create(
                model="llama3.2",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.3
            )
            reply = response.choices[0].message.content
            self.root.after(0, self.append_chat, f"Amy: {reply}")
            speak(reply)
        except:
            self.root.after(0, self.append_chat, "Amy: Brain link failed, Boss.")