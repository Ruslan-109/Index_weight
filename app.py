from tkinter import *

root = Tk()
root.geometry("400x300")
root.title("Index weight")

def calculate_bmi():
    height = entry_height.get()
    weight = entry_weight.get()

    if not height or not weight:
        lbl_result.config(text="Пожалуйста, введите значения роста и веса.")
        return

    height = float(height)
    weight = float(weight)

    if height <= 0 or weight <= 0:
        lbl_result.config(text="Рост и вес должны быть положительными числами.")
        return

    bmi = weight / (height ** 2)
    if bmi < 18.5:
        lbl_result.config(text=f"Ваш ИМТ: {bmi:.2f} (Недостаточный вес)")
    elif bmi < 25:
        lbl_result.config(text=f"Ваш ИМТ: {bmi:.2f} (Нормальный вес)")
    else:
        lbl_result.config(text=f"Ваш ИМТ: {bmi:.2f} (Избыточный вес)")

def clear_entries():
    entry_height.delete(0, END)
    entry_weight.delete(0, END)
    lbl_result.config(text=" ")

lbl_frame = Frame(root)
lbl_frame.pack(pady=20)

lbl_1 = Label(lbl_frame, text="Рост (м):")
lbl_1.grid(column=0, row=0, padx=10, pady=5)
entry_height = Entry(lbl_frame)
entry_height.grid(column=1, row=0, padx=10, pady=5)
lbl_2 = Label(lbl_frame, text="Вес (кг):")
lbl_2.grid(column=0, row=1, padx=10, pady=5)
entry_weight = Entry(lbl_frame)
entry_weight.grid(column=1, row=1, padx=10, pady=5)

button_frame = Frame(root)
button_frame.pack(pady=20)

button_calculate = Button(button_frame, text="Calculate BMI", command=calculate_bmi)
button_calculate.grid(column=0, row=0, padx=10, pady=10)
button_clear = Button(button_frame, text="Clear", command=clear_entries)
button_clear.grid(column=1, row=0, padx=10, pady=10)

result_frame = Frame(root)
result_frame.pack(pady=20)

lbl_result = Label(result_frame, text=" ")
lbl_result.pack()


root.mainloop()

