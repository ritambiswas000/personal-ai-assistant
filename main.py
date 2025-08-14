import pyttsx3
import speech_recognition as sr
import random
import webbrowser
import datetime


engine = pyttsx3.init()
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)
engine.setProperty('rate', 200)


def speak(audio):
    engine.say(audio)
    engine.runAndWait()

def command():
    content=" "
    while content  == " ":
        # obtain audio from the microphone
        r = sr.Recognizer()
        with sr.Microphone() as source:
            print("Say something!")
            audio = r.listen(source)

        # recognize speech using Google Speech Recognition
        try:
            content =r.recognize_google(audio,language='en-in')
            print("You said .... " + content )
        except Exception as e:
            print("Please try again...")

    return content 


def main_process():
    while True:
        request = command().lower()
        if "hello" in request:
            speak("welcome, How can I help You.")
        elif "play music" in request:
            speak("play music")
            song = (1,2,3,4)
            song=random.randint(1,4)
            if song==1:
                webbrowser.open("https://youtu.be/so2HoeW9gPA?si=En6MkQZhFHutzoFj")
            elif song==2:
                webbrowser.open("https://youtu.be/2-244sTF7Iw?si=c61jmDLlxDX0kxIs")
            elif song==3:
                webbrowser.open("https://youtu.be/yRBuGmD_a_M?si=bFyBeGg2yPmrEZ7c")
            elif song==4:
                webbrowser.open("https://www.youtube.com/results?search_query=play+music")
        elif "say time" in request:
            speak("Current time is "+str(datetime.datetime.now().strftime("%H:%M")))
        elif "say date" in request:
            speak("todays date is "+ str(datetime.datetime.now().strftime("%d/%m/%Y")))
        break
main_process()