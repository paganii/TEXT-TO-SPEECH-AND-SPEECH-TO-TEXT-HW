from tkinter import *
from gtts import gTTS #Google Text to Speech - to utilize gtts library to convert text to speech
import os # python library that helps connect interaction betweeen os system to play audio file.

root=Tk()
root.title("TEXT TO SPEECH.com")
root.geometry("670x670")
root.config(background="purple")

def translatee():
    text=puttext.get()
    audio = gTTS(text, lang="it")
    audio.save("Output.mp3")
    os.system("Output.mp3")

puttext = Entry(root, text="Type your text to convert..", width="200")
puttext.place(x=310, y=310)
Button(root, text="Translate", command=translatee).place(x=335, y=335)


root.mainloop()