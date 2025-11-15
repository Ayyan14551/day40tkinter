from tkinter import *
window = Tk()
window.title("Inch to Cm Converter")
window.geometry("300x150")
def convert():
 inches = entry.get()
 if inches == "":
  result_label.config(text="Please enter a value")
 elif inches.replace(".", "", 1).isdigit():
  inches = float(inches)
  cm = inches * 2.54
  result_label.config(text=f"{cm:.2f} cm")
 else:
  result_label.config(text="Invalid input! Numbers only.")
label = Label(window, text="Enter value in Inches:")
label.pack(pady=5)
entry = Entry(window)
entry.pack(pady=5)
convert_btn = Button(window, text="Convert", command=convert)
convert_btn.pack(pady=5)
result_label = Label(window, text="Result will appear here")
result_label.pack(pady=5)
window.mainloop()