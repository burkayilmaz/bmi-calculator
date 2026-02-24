from tkinter import *

window = Tk()
window.title("BMI Calculator")
window.minsize(width=300, height=250)
window.config(padx=20, pady=20)

bmi_label_kg = Label(text="Enter Your Weight (kg)")
bmi_label_kg.config(padx=10, pady=10)
bmi_label_kg.pack()

bmi_entry_kg = Entry(width=13)
bmi_entry_kg.pack()

bmi_label_cm = Label(text="Enter Your Height (cm)")
bmi_label_cm.config(padx=10, pady=10)
bmi_label_cm.pack()

bmi_entry_cm = Entry(width=13)
bmi_entry_cm.pack()


bmi_button = Button(text="Calculate")
bmi_button.pack()


window.mainloop()