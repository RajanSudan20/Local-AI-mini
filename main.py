import os
import webbrowser

import psutil
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import make_pipeline
from brain import Brain

class SmartAssistant:
    def __init__(self):
        print("Initializing AI model...")
        self._init_model()
        self.brain = Brain()
        self.brain.start_monitoring()
        print("System monitoring started in the background.")
import datetime
def log_activity(event_type, details):
    with open("activity_log.txt", "a") as f:
        f.write(f"[{datetime.datetime.now()}] {event_type}: {details}\n")
        with open("activity_log.txt", "r") as f:
            print(f.read())
def show_startup_summary():
    if not os.path.exists("activity_log.txt"):
        print("No activity history found.")
        return
    print("Smart Assistant is starting up...")
    print("System monitoring is active in the background.")
    print("You can enter commands to interact with the assistant.")

class SmartAssistant:
    def _init_model(self):
        training_data = [
            ("check system health", "system_status"),
            ("how much ram is free", "system_status"),
            ("check cpu usage", "system_status"),
            ("check battery status", "system_status"),
            ("check disk space", "system_status"),
            ("check network connectivity", "system_status"),
            ("open browser", "open_browser"),
            ("launch web browser", "open_browser"),
            ("start browser", "open_browser"),
            ("open google", "open_browser"),
            ("open youtube", "open_youtube"),
            ("open gmail", "open_gmail"),
            ("check mail", "open_gmail"),
            ("open claude", "open_claude"),
            ("open whatsapp", "open_whatsapp"),
            ("open visual studio code", "open_vscode"),
            ("launch vscode", "open_vscode"),
            ("start visual studio code", "open_vscode"),
            ("open code editor", "open_vscode"),
            ("open github", "open_github"),
            ("launch github", "open_github"),
            ("start github", "open_github"),
            ("open github repository", "open_github"),
            ("check github issues", "open_github"),
            ("open stackoverflow", "open_stackoverflow"),
            ("launch stackoverflow", "open_stackoverflow"),
            ("start stackoverflow", "open_stackoverflow"),
            ("open stack overflow", "open_stackoverflow"),
            ("check stackoverflow questions", "open_stackoverflow"),
            ("open stack overflow questions", "open_stackoverflow"),
            ("open stack overflow answers", "open_stackoverflow"),
            ("open stack overflow discussions", "open_stackoverflow"),
            ("organize downloads", "organize_files"),
            ("clean downloads folder", "organize_files"),
            ("start coding mode", "coding_mode"),
            ("coding assistant start karo", "coding_mode"),
            ("show history", "show_history"),
            ("show activity log", "show_history"),
            ("show activity history", "show_history"),
            ("exit", "exit"),
        ]
        texts, intents = zip(*training_data)
        self.model = make_pipeline(TfidfVectorizer(), MultinomialNB())
        self.model.fit(texts, intents)
    def show_history(self):
        try:
            with open("activity_log.txt", "r") as f:
                history = f.read()
                if history:
                    print("Activity History:")
                    print(history)
                else:
                    print("No activity history found.")
        except FileNotFoundError:
            print("No activity history found.")

    def check_system_health(self):
        cpu_usage = psutil.cpu_percent(interval=0.5)
        ram_usage = psutil.virtual_memory().percent
        disk_usage = psutil.disk_usage(os.path.abspath(os.sep)).percent
        battery = psutil.sensors_battery()
        battery_status = f"{battery.percent}%" if battery else "No battery detected"

        print(f"CPU Usage: {cpu_usage}%")
        print(f"RAM Usage: {ram_usage}%")
        print(f"Disk Usage: {disk_usage}%")
        print(f"Battery Status: {battery_status}")
        if ram_usage > 80:
            print("Warning: RAM usage is high!")

    def coding_assistant(self):
        print("Coding Assistant is ready to help with your coding tasks!")
        webbrowser.open("https://github.com")
        webbrowser.open("https://hackclub.com")
        webbrowser.open("https://claude.com")
        self.open_vscode()

    def open_browser(self):
        print("Opening web browser...")
        webbrowser.open("https://www.google.com")

    def open_youtube(self):
        print("Opening YouTube...")
        webbrowser.open("https://www.youtube.com")

    def open_gmail(self):
        print("Opening Gmail...")
        webbrowser.open("https://mail.google.com")

    def open_claude(self):
        print("Opening Claude...")
        webbrowser.open("https://claude.com")

    def open_whatsapp(self):
        print("Opening WhatsApp...")
        webbrowser.open("https://web.whatsapp.com")

    def open_github(self):
        print("Opening GitHub...")
        webbrowser.open("https://github.com")

    def open_vscode(self):
        print("Opening Visual Studio Code...")
        vscode_path = os.path.expandvars(
            r"%LOCALAPPDATA%\Programs\Microsoft VS Code\Code.exe"
        )
        if os.path.exists(vscode_path):
            os.startfile(vscode_path)
        else:
            print("Visual Studio Code is not installed.")
            print("Install it from https://code.visualstudio.com/")

    def open_stackoverflow(self):
        print("Opening Stack Overflow...")
        webbrowser.open("https://stackoverflow.com")

    def process_command(self, query: str) -> bool:
        probabilities = self.model.predict_proba([query])[0]
        if max(probabilities) < 0.35:
            print("Sorry, I didn't understand that command.")
            return True

        intent = self.model.predict([query])[0]
        actions = {
            "system_status": self.check_system_health,
            "open_browser": self.open_browser,
            "open_youtube": self.open_youtube,
            "open_gmail": self.open_gmail,
            "open_claude": self.open_claude,
            "open_whatsapp": self.open_whatsapp,
            "open_vscode": self.open_vscode,
            "open_github": self.open_github,
            "open_stackoverflow": self.open_stackoverflow,
            "organize_files": self.organize_downloads,
            "coding_mode": self.coding_assistant,
            "show_history": self.show_history,
        }
        if intent == "exit":
            print("Exiting Smart Assistant. Goodbye!")
            return False
        action = actions.get(intent)
        if action:
            action()
        else:
            print("Sorry, I didn't understand that command.")
        return True

    def run(self):
        print("Smart Assistant is ready. Type 'exit' to quit.")
        while True:
            try:
                user_input = input("Enter your command: ").strip().lower()
                if user_input and not self.process_command(user_input):
                    break
            except KeyboardInterrupt:
                print("\nExiting Smart Assistant. Goodbye!")
                break

    def organize_downloads(self):
        downloads_folder = os.path.join(os.path.expanduser("~"), "Downloads")
        if not os.path.isdir(downloads_folder):
            print("Downloads folder does not exist.")
            return

        folder_structure = {
            "Images": {".jpg", ".jpeg", ".png", ".gif"},
            "Documents": {".pdf", ".docx", ".txt"},
            "Audio": {".mp3", ".wav"},
            "Videos": {".mp4", ".avi", ".mkv"},
            "Others": set(),
        }
        for filename in os.listdir(downloads_folder):
            source = os.path.join(downloads_folder, filename)
            if not os.path.isfile(source):
                continue
            extension = os.path.splitext(filename)[1].lower()
            category = next(
                (name for name, extensions in folder_structure.items()
                 if extension in extensions),
                "Others",
            )
            target_folder = os.path.join(downloads_folder, category)
            os.makedirs(target_folder, exist_ok=True)
            destination = os.path.join(target_folder, filename)
            if not os.path.exists(destination):
                os.rename(source, destination)
                print(f"Moved {filename} to {category}")
    def process_command(self, query: str) -> bool:
        probabilities = self.model.predict_proba([query])[0]
        if max(probabilities) < 0.35:
            print("Sorry, I didn't understand that command,Is this is a new command? If yes, please add it to the training data.")
            user_intend = input("Please enter the intent for this command: ").strip().lower()
            if user_intend:
                self.model.fit([query], [user_intend])
                print(f"Added new command '{query}' with intent '{user_intend}' to the model.")
            return True

        intent = self.model.predict([query])[0]
        actions = {
            "system_status": self.check_system_health,
            "open_browser": self.open_browser,
            "open_youtube": self.open_youtube,
            "open_gmail": self.open_gmail,
            "open_claude": self.open_claude,
            "open_whatsapp": self.open_whatsapp,
            "open_vscode": self.open_vscode,
            "open_github": self.open_github,
            "open_stackoverflow": self.open_stackoverflow,
            "organize_files": self.organize_downloads,
            "coding_mode": self.coding_assistant,
        }
        if intent == "exit":
            print("Exiting Smart Assistant. Goodbye!")
            return False
        action = actions.get(intent)
        if action:
            action()
        else:
            print("Sorry, I didn't understand that command.")
        return True
if __name__ == "__main__":
    SmartAssistant().run()

            
            
    

    