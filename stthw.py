from tkinter import *
import speech_recognition as machine
from tkinter.filedialog import *
root = Tk()
root.geometry("700x700")
root.title("Translate Speech to Text")
Label(root, text="Voice notepad").place(x=620, y=620)
def tosave():

def tospeak():

Button(root, text="Save", command=tosave).place(x=320, y=100)
Button(root, text="Speak", command=tospeak).place(x=320, y=320)