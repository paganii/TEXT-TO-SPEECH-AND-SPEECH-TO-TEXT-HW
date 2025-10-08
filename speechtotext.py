from tkinter import *
import speech_recognition as sr
from tkinter import messagebox
from tkinter.filedialog import *
root=Tk()
root.geometry("700x700")
root.title("Speech to Text")
textoutput=Text(root, width="60", height="4")
textoutput.place(x=100, y=100)
def startspeak():
    a = sr.Recognizer() # initialize/start Recognizer
    with sr.Microphone() as source: # Source of audio -> Microphone
        print("Speak anything..")
        Label(root, text="Speak anything").place(x=200, y=550)
        audio=a.listen(source)
        try:
            text=a.recognize_google(audio)
        except:
            text="Error couldn't recognize your voice"
        textoutput.delete(1.0, END)
        textoutput.insert(END, text)
def savetextt():
    filee = asksaveasfile(defaultextension=".txt")
    if filee:
        print(textoutput.get(1.0, END), file=filee)
    else:
        messagebox.showwarning("Warning", "Text not saved.")
        
    
Label(root, text="Voice notepad").place(x=200, y=50)
Speak = Button(root, text="Start speaking..", command=startspeak).place(x=200, y=300)
Save = Button(root, text="Save text", command=savetextt).place(x=200, y=250)


root.mainloop()