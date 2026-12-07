from tkinter import Tk, Button, Label

root = Tk()  # Create a GUI window
root.title(" this is my first app ")  
root.geometry("300x100")  # Set window size

label = Label(root, text="Hello, adil kahn ", font=("Arial", 34))
label.pack(pady=18)  # Display text

button = Button(root, text="Click Me", command=lambda: label.config(text="You clicked!"))
button.pack(pady=5)  # Button updates label text

root.mainloop()  # Start GUI event loop
