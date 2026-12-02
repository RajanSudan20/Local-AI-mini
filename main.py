import os
import webbrowser
import psutil
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.native_bayes import MultinomialNB
from sklearn.pipeline import make_pipeline

class SmartAssistant:
    def __init__(self):
        print("Initalizing AI Model...")
        self._init_model()
    def _init_model(self):

training_data =[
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
    ("open youtube", "open_browser"),
    ("open gmail", "open_browser"),
    ("check mail", "open_browser"),
    ("open claude" , "open_browser"),
    ("open watsapp", "open_browser"),
    ("open visual studio code","open_vscode"),
    ("launch vscode","open_vscode"),
    ("start visual studio code","open_vscode"),
    ("open code editor","open_vscode"),
    ("open github","open_github"),
    ("launch github","open_github"),
    ("start github","open_github"),
    ("open github repository","open_github"),
    ("check github issues","open_github"),
    ("open stackoverflow","open_stackoverflow"),
    ("launch stackoverflow","open_stackoverflow"),
    ("start stackoverflow","open_stackoverflow"),
    ("open stack overflow","open_stackoverflow"),
    ("check stackoverflow questions","open_stackoverflow"),
    ("open stack overflow questions","open_stackoverflow"),
    ("open stack overflow answers","open_stackoverflow"),
    ("open stack overflow discussions","open_stackoverflow"),
    ("exit" , "exit")

]
x = [text for text, _ in training_data]
y = [intend for _, intend in training_data]

self.model = make_pipeline(TfidVectorizer(), MultinomialNB())
self.model.fit(x,y)
