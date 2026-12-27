import tkinter as tk
from tkinter import messagebox

# 1. MAIN WINDOW
app = tk.Tk()
app.title("HealthMate - BMI Calculator | By Mounika")
app.geometry("420x680")
app.minsize(380, 600)
app.resizable(True, True)
app.config(bg="#F8F9FF")

# 2. HEADER
header = tk.Frame(app, bg="#7C3AED", height=105)
header.pack(fill="x")
header.pack_propagate(False)

tk.Label(
    header, text="HealthMate",
    font=("Arial", 24, "bold"),
    bg="#7C3AED", fg="white"
).pack(pady=(10, 0))

tk.Label(
    header, text="Know Your Body - Stay Healthy",
    font=("Arial", 10),
    bg="#7C3AED", fg="#DDD6FE"
).pack()

tk.Label(
    header, text="By Mounika | OIBSIP",
    font=("Arial", 9, "bold"),
    bg="#7C3AED", fg="white"
).pack(pady=3)

# 3. MAIN CARD
card = tk.Frame(app, bg="white", padx=18, pady=8)
card.pack(padx=18, pady=8, fill="x")

def create_label(text):
    return tk.Label(
        card, text=text,
        font=("Arial", 10, "bold"),
        bg="white", fg="#1F2937",
        anchor="w"
    )

def create_entry():
    entry = tk.Entry(
        card, font=("Arial", 12),
        bg="#EDE9FE", relief="flat",
        justify="center", fg="#111827"
    )
    entry.pack(fill="x", ipady=5, pady=(1, 5))
    return entry

# 4. INPUT FIELDS
create_label("YOUR NAME").pack(fill="x")
name_entry = create_entry()

create_label("WEIGHT (in kg)").pack(fill="x")
weight_entry = create_entry()

create_label("HEIGHT (in cm)").pack(fill="x")
height_entry = create_entry()

# 5. GENDER SELECTION
create_label("SELECT GENDER").pack(fill="x", pady=(1, 3))

gender_var = tk.StringVar(value="Girl")

gender_frame = tk.Frame(card, bg="white")
gender_frame.pack(fill="x", pady=(0, 3))

boy_radio = tk.Radiobutton(
    gender_frame, text="BOY",
    variable=gender_var, value="Boy",
    font=("Arial", 11, "bold"),
    bg="#DBEAFE", fg="#1D4ED8",
    selectcolor="#BFDBFE",
    indicatoron=False, pady=5,
    cursor="hand2"
)
boy_radio.pack(side="left", padx=(0, 8), fill="x", expand=True)

girl_radio = tk.Radiobutton(
    gender_frame, text="GIRL",
    variable=gender_var, value="Girl",
    font=("Arial", 11, "bold"),
    bg="#FCE7F3", fg="#BE185D",
    selectcolor="#FBCFE8",
    indicatoron=False, pady=5,
    cursor="hand2"
)
girl_radio.pack(side="left", fill="x", expand=True)

# 6. BMI METER
tk.Label(
    card, text="YOUR BMI METER",
    font=("Arial", 9, "bold"),
    bg="white", fg="#9CA3AF"
).pack(pady=(4, 3))

meter_bg = tk.Frame(card, bg="#E5E7EB", height=13)
meter_bg.pack(fill="x")
meter_bg.pack_propagate(False)

meter_fill = tk.Frame(meter_bg, bg="#7C3AED", width=10)
meter_fill.pack(side="left", fill="y")

# 7. RESULT DISPLAY
result_big = tk.Label(
    card, text="--",
    font=("Arial", 30, "bold"),
    bg="white", fg="#7C3AED"
)
result_big.pack(pady=(4, 0))

result_category = tk.Label(
    card, text="Enter details to see magic",
    font=("Arial", 11, "bold"),
    bg="white", fg="#6B7280",
    wraplength=320
)
result_category.pack()

result_tip = tk.Label(
    card, text="",
    font=("Arial", 9),
    bg="white", fg="#4B5563",
    wraplength=320, justify="center"
)
result_tip.pack(pady=(3, 0))

result_ideal = tk.Label(
    card, text="",
    font=("Arial", 9, "bold"),
    bg="white", fg="#7C3AED",
    wraplength=320
)
result_ideal.pack(pady=(3, 0))

# 8. BMI CALCULATION
def calculate_bmi():
    try:
        name = name_entry.get().strip().title() or "Friend"
        gender = gender_var.get()

        weight = float(weight_entry.get())
        height = float(height_entry.get())

        if weight <= 0 or height <= 0:
            messagebox.showwarning(
                "Oops!", "Please enter positive numbers!"
            )
            return

        height_m = height / 100
        bmi = round(weight / (height_m ** 2), 2)

        min_weight = round(18.5 * height_m ** 2, 1)
        max_weight = round(24.9 * height_m ** 2, 1)

        title_word = (
            "Handsome Boy" if gender == "Boy"
            else "Beautiful Girl"
        )

        if bmi < 18.5:
            category = "Underweight"
            color = "#3B82F6"
            tip = "Eat a balanced diet with enough protein and nutrients."

        elif bmi < 24.9:
            category = "Perfectly Healthy"
            color = "#10B981"
            tip = (
                f"Well done {name}! You are a {title_word}. "
                "Keep maintaining healthy habits!"
            )

        elif bmi < 29.9:
            category = "Little Overweight"
            color = "#F59E0B"
            tip = "Try regular physical activity and balanced meals."

        else:
            category = "Need Care"
            color = "#EF4444"
            tip = (
                "Focus on healthy habits. "
                "Consider consulting a healthcare professional."
            )

        result_big.config(text=str(bmi), fg=color)

        result_category.config(
            text=f"{name}, You are {category}",
            fg=color
        )

        result_tip.config(text=tip)

        result_ideal.config(
            text=f"Ideal Weight: {min_weight} - {max_weight} kg"
        )

        meter_width = int(((bmi - 15) / 25) * 300)
        meter_width = max(10, min(300, meter_width))

        meter_fill.config(bg=color, width=meter_width)

    except ValueError:
        messagebox.showerror(
            "Error", "Please enter valid numbers only!"
        )

# 9. BUTTONS
button_frame = tk.Frame(app, bg="#F8F9FF")
button_frame.pack(fill="x", padx=18, pady=(0, 2))

calc_button = tk.Button(
    button_frame,
    text="CHECK MY BMI",
    font=("Arial", 13, "bold"),
    bg="#7C3AED", fg="white",
    relief="flat", cursor="hand2",
    command=calculate_bmi
)
calc_button.pack(fill="x", ipady=7)

# 10. CLEAR FUNCTION
def clear_all():
    name_entry.delete(0, tk.END)
    weight_entry.delete(0, tk.END)
    height_entry.delete(0, tk.END)

    gender_var.set("Girl")

    result_big.config(text="--", fg="#7C3AED")
    result_category.config(
        text="Enter details to see magic",
        fg="#6B7280"
    )
    result_tip.config(text="")
    result_ideal.config(text="")
    meter_fill.config(bg="#7C3AED", width=10)

clear_button = tk.Button(
    button_frame,
    text="Clear & Try Again",
    font=("Arial", 10),
    bg="white", fg="#7C3AED",
    relief="flat", cursor="hand2",
    command=clear_all
)
clear_button.pack(pady=4)

# 11. FOOTER
tk.Label(
    app, text="Made by Mounika",
    font=("Arial", 9),
    bg="#F8F9FF", fg="#9CA3AF"
).pack(pady=2)

# 12. RUN APPLICATION
app.mainloop()


