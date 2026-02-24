from tkinter import *

def calculate_bmi():
    weight = bmi_entry_kg.get()
    height = bmi_entry_cm.get()

    if weight == "" or height == "":
        result_label.config(text="Please enter both weight and height", fg="red")
        return
    try:
        w = float(weight)
        h = float(height) / 100
        bmi = w / (h ** 2)

        if bmi < 18.5:
            category = "Underweight"
        elif 18.5 <= bmi <= 25:
            category = "Normal"
        elif 25 <= bmi <= 30:
            category = "Overweight"
        else:
            category = "Obese"
        result_label.config(text=f"Your BMI is: {round(bmi, 2)}\nStatus: {category}", fg="green")
    except ValueError:
        result_label.config(text="Please enter only numbers", fg="red")

window = Tk()
window.title("BMI Calculator")
window.minsize(width=300, height=300)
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


bmi_button = Button(text="Calculate", command=calculate_bmi)
bmi_button.pack()

result_label = Label(text="", font=("Arial", 10, "bold"))
result_label.config(pady=10)
result_label.pack()

window.mainloop()