import spacy
from functions import *
nlp = spacy.load("en_core_web_sm")


def main():
    print("Hello, what can I do for you?\n")
    vstup = nlp(input().lower())
    checkf_commands(vstup)

def checkf_commands(vstup):
    command_found = False
    for token in vstup: 
        if token.lemma_ == "open":
            command_found = True 
            if any(site.lemma_ == "youtube" for site in vstup):
                open_browser("youtube")
                print("Opening youtube...")
                tts("Opening youtube...")
                break
            elif any(site.lemma_ == "github" for site in vstup):
                open_browser("github")
                print("Opening github...")
                tts("Opening github...")
                break
            else:
                open_browser(str(input("What do you want me to open?\n")))
                break
        elif token.text in ["wikipedia", "wiki"] and not any(tok.lemma_ == "annoy" for tok in vstup):
            command_found = True
            wikipedia_scrap(input("What do you want me to fetch from wikipedia?\n"))        
    if not command_found:
        tts("No command found.")
        print("No command found.")
        main()
main()