# Import all tkinter components to build the GUI
from tkinter import *

# Import webbrowser module to open a link in the default browser
import webbrowser

# Function that runs when the button is clicked
def myfunction():
    # Open a specific image URL in the default web browser
    webbrowser.open("https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcT3ZcOHoYPqhlATe0NbTir4qTlsOnNuPxwZeH4uEU73eCsFVKo83Ab3dwzIiE869x_W3E5ppWueXm1XIWvp_CZFSaNjbHCVzI1dgDLMXFs&s=10")


# Create the main application window
myframe = Tk()

# Set a clean and professional window title
myframe.title("Motivation App")

# Set the window size (width x height)
myframe.geometry("500x300")

# Create a title label inside the window
lable = Label(myframe, text="Click the button for motivation!", font="Tahoma 20 bold")

# Add the label to the window with vertical spacing
lable.pack(pady=30)

# Create a button that opens the link when clicked
botom = Button( myframe,  text="Click Me", fg="white",   bg="pink",  padx=10,  pady=10, font="Helvetica 17 bold",command=myfunction)

# Add the button to the window
botom.pack()

# Start the main event loop (keeps the app running)
myframe.mainloop()












myframe.mainloop()
