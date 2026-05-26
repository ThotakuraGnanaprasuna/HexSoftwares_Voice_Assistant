import speech_recognition as sr
import pyttsx3


print("================================")
print("   STUDENT VOICE ASSISTANT")
print("================================")


recognizer = sr.Recognizer()
engine = pyttsx3.init()


with sr.Microphone() as source:

    print("Listening... Please speak")

    
    audio = recognizer.listen(source)

    try:
        
        text = recognizer.recognize_google(audio)

        print("You said:", text)

        
        engine.say("You said " + text)

        engine.runAndWait()

    except:
        print("Sorry! I could not understand your voice.")
        engine.say("Sorry! I could not understand your voice.")
        engine.runAndWait()
        
        
