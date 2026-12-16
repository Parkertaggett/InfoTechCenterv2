
import tkinter as tk

def show_fuel(parent, show_welcome):

    fuel_frame = tk.Frame(parent, bg="#0B1220")

    BG = "#0B1220"
    CARD = "#151F30"
    BLUE = "#00BFFF"
    WHITE = "#FFFFFF"
    GRAY = "#AAB7C4"
    GREEN = "#00E6A0"

    gas_level = 75
    mpg = 28
    tank_capacity = 15
    miles_until_empty = (gas_level / 100) * mpg * tank_capacity

    title = tk.Label(
        fuel_frame,
        text="INFOTECHCENTER",
        font=("Arial", 22, "bold"),
        fg=BLUE,
        bg=BG
    )
    title.pack(pady=(20, 5))

    subtitle = tk.Label(
        fuel_frame,
        text="FUEL INFORMATION",
        font=("Arial", 11, "bold"),
        fg=GRAY,
        bg=BG
    )
    subtitle.pack(pady=(0, 20))

    card = tk.Frame(fuel_frame, bg=CARD, padx=25, pady=20)
    card.pack(padx=35, fill="x")

    tk.Label(
        card,
        text="CURRENT FUEL LEVEL",
        font=("Arial", 11, "bold"),
        fg=GRAY,
        bg=CARD
    ).pack()

    tk.Label(
        card,
        text=f"{gas_level}%",
        font=("Arial", 38, "bold"),
        fg=GREEN,
        bg=CARD
    ).pack(pady=5)

    progress_bg = tk.Frame(card, bg="#303B46", height=13)
    progress_bg.pack(fill="x", pady=10)
    progress_bg.pack_propagate(False)

    progress_fill = tk.Frame(
        progress_bg,
        bg=GREEN,
        width=progress_bg.winfo_width(),
        height=13
    )
    progress_fill.place(relwidth=gas_level / 100, relheight=1)

    if gas_level <= 20:
        status = "WARNING: LOW FUEL"
        status_color = "#FF5555"
    else:
        status = "FUEL LEVEL: GOOD"
        status_color = GREEN

    tk.Label(
        card,
        text=status,
        font=("Arial", 10, "bold"),
        fg=status_color,
        bg=CARD
    ).pack(pady=5)

    details = tk.Frame(fuel_frame, bg=BG)
    details.pack(pady=18)

    tk.Label(
        details,
        text=f"MPG: {mpg}",
        font=("Arial", 13, "bold"),
        fg=WHITE,
        bg=BG
    ).pack(pady=3)

    tk.Label(
        details,
        text=f"Tank Capacity: {tank_capacity} gallons",
        font=("Arial", 13),
        fg=GRAY,
        bg=BG
    ).pack(pady=3)

    tk.Label(
        details,
        text=f"Estimated Range: {miles_until_empty:.0f} miles",
        font=("Arial", 13, "bold"),
        fg=BLUE,
        bg=BG
    ).pack(pady=3)

    back_button = tk.Button(
        fuel_frame,
        text="← BACK TO WELCOME",
        font=("Arial", 11, "bold"),
        bg=BLUE,
        fg=BG,
        activebackground=GREEN,
        relief="flat",
        cursor="hand2",
        padx=20,
        pady=10,
        command=show_welcome
    )
    back_button.pack(pady=15)

    return fuel_frame
