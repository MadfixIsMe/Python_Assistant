import pyttsx3
import os
import webbrowser as web
import requests
import subprocess
import pyautogui
import time
import random

talktospeech = pyttsx3.init()

def open_browser(text):
    web.open(f'www.{text}.com')

def tts(tts_text):
    talktospeech.say(tts_text)
    talktospeech.runAndWait()

def wikipedia_scrap(word):
    headers = {"User-Agent": "MyAssistant/1.0"}
    scrap = requests.get(url= f"https://en.wikipedia.org/api/rest_v1/page/summary/{word}", headers=headers)
    
    if scrap.status_code == 200:
        text = scrap.json()
        print(text.get("extract", "No summary avaliable."))
    else:
        print(f"Error: {scrap.status_code}")

def annoy_wiki():
    annoyments = ["You're small :D", "lil ankle biter"]
    num = random.randint(0, len(annoyments)-1)
    reply = annoyments[num]
    subprocess.Popen([
    r"C:\Users\aluka\AppData\Local\Discord\Update.exe",
    "--processStart", "Discord.exe"])

    time.sleep(10)

    pyautogui.click(x=471, y=65)
    pyautogui.write("kim", interval=0.05)
    pyautogui.press("enter")
    pyautogui.write(reply, interval=0.3)
    pyautogui.press("enter")