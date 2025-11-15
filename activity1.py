from tkinter import*
window=Tk()
window.title("event handler")
window.geometry("300x300")
def handle_keypress(event):
    """print the chrecter assosiated to the key pressed"""
    print(event.char)
window.bind("<Key>",handle_keypress)
def handle_click(event):
    print("\nthe butten was pressed")
button=Button(text="click me")
button.pack()
button.bind("<Button-1>",handle_click)
window.mainloop()