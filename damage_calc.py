import tkinter as tk
from tkinter import ttk, messagebox


def custom_round_damage(value):
    whole = int(value)
    decimal = value - whole

    if decimal <= 0.25:
        return whole
    elif decimal < 0.75:
        return whole + 0.5
    else:
        return whole + 1


def calculate_damage():
    atk = float(attacker_attack_var.get())
    defense = float(defender_defense_var.get())
    atk_roll = float(attacker_dice_var.get())
    def_roll = float(defender_dice_var.get())

    if defense == 0 or def_roll == 0:
        messagebox.showerror("Error", "Defense and defender dice roll must be non-zero.")
        return

    damage = (atk_roll / def_roll) * (atk / defense)
    damage = max(0, custom_round_damage(damage))

    result_var.set(f"Damage: {damage}")


def clear_fields():
    attacker_attack_var.set("")
    defender_defense_var.set("")
    attacker_dice_var.set("")
    defender_dice_var.set("")
    result_var.set("Damage: ")


# Create main window
root = tk.Tk()
root.title("Damage Calculator")
root.geometry("360x360")
root.resizable(False, False)

# Variables
attacker_attack_var = tk.StringVar()
defender_defense_var = tk.StringVar()
attacker_dice_var = tk.StringVar()
defender_dice_var = tk.StringVar()
result_var = tk.StringVar(value="Damage: ")

# Main frame
frame = ttk.Frame(root, padding=15)
frame.pack(fill="both", expand=True)

# Title
title_label = ttk.Label(frame, text="Damage Calculator", font=("Arial", 14, "bold"))
title_label.grid(row=0, column=0, columnspan=2, pady=(0, 15))

# Input fields
ttk.Label(frame, text="Attacker Attack:").grid(row=1, column=0, sticky="w", pady=5)
ttk.Entry(frame, textvariable=attacker_attack_var, width=18).grid(row=1, column=1, pady=5)

ttk.Label(frame, text="Defender Defense:").grid(row=2, column=0, sticky="w", pady=5)
ttk.Entry(frame, textvariable=defender_defense_var, width=18).grid(row=2, column=1, pady=5)

ttk.Label(frame, text="Attacker Dice Roll:").grid(row=3, column=0, sticky="w", pady=5)
ttk.Entry(frame, textvariable=attacker_dice_var, width=18).grid(row=3, column=1, pady=5)

ttk.Label(frame, text="Defender Dice Roll:").grid(row=4, column=0, sticky="w", pady=5)
ttk.Entry(frame, textvariable=defender_dice_var, width=18).grid(row=4, column=1, pady=5)

# Buttons
button_frame = ttk.Frame(frame)
button_frame.grid(row=5, column=0, columnspan=2, pady=15)

ttk.Button(button_frame, text="Calculate", command=calculate_damage).pack(side="left", padx=5)
ttk.Button(button_frame, text="Clear", command=clear_fields).pack(side="left", padx=5)

# Result
result_label = ttk.Label(frame, textvariable=result_var, font=("Arial", 12, "bold"))
result_label.grid(row=6, column=0, columnspan=2, pady=10)

root.mainloop()