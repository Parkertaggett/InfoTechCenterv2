
import tkinter as tk
from tkinter import messagebox
import subprocess
import sys
import os

# -----------------------------
# MAIN WINDOW
# -----------------------------

window = tk.Tk()
window.title("InfoTechCenter")
window.geometry("600x500")
window.configure(bg="#0B1220")
window.resizable(False, False)

# Colors
BG = "#0B1220"
CARD = "#151F30"
BLUE = "#00BFFF"
WHITE = "#FFFFFF"
GRAY = "#AAB7C4"
GREEN = "#00E6A0"


# -----------------------------
# OPEN OTHER PAGES
# -----------------------------

def open_page(filename):

    folder = os.path.dirname(os.path.abspath(__file__))
    file_path = os.path.join(folder, filename)

    if os.path.exists(file_path):

        try:
            subprocess.Popen(
                [sys.executable, file_path],
                cwd=folder
            )

        except Exception as error:
            messagebox.showerror(
                "Launch Error",
                str(error)
            )

    else:
        messagebox.showerror(
            "File Not Found",
            f"{filename} could not be found!\n\n"
            "Make sure it is in the same folder as this file."
        )


def open_fuel():
    open_page("Fuel.py")


def open_weather():
    open_page("Weather.py")


# -----------------------------
# LOADING SCREEN
# -----------------------------

loading_frame = tk.Frame(window, bg=BG)
loading_frame.pack(fill="both", expand=True)

loading_title = tk.Label(
    loading_frame,
    text="INFOTECHCENTER",
    font=("Arial", 27, "bold"),
    fg=BLUE,
    bg=BG
)
loading_title.pack(pady=(145, 12))

loading_subtitle = tk.Label(
    loading_frame,
    text="INITIALIZING YOUR EXPERIENCE",
    font=("Arial", 10, "bold"),
    fg=GRAY,
    bg=BG
)
loading_subtitle.pack(pady=8)

# Progress bar background
bar_background = tk.Frame(
    loading_frame,
    bg="#263448",
    width=350,
    height=10
)
bar_background.pack(pady=15)
bar_background.pack_propagate(False)

# Progress bar
progress_bar = tk.Frame(
    bar_background,
    bg=BLUE,
    width=0,
    height=10
)
progress_bar.place(x=0, y=0)

progress_text = tk.Label(
    loading_frame,
    text="0%",
    font=("Arial", 10, "bold"),
    fg=WHITE,
    bg=BG
)
progress_text.pack(pady=5)


# -----------------------------
# WELCOME SCREEN
# -----------------------------

def show_welcome_screen():

    loading_frame.destroy()

    # Main container
    main_frame = tk.Frame(window, bg=BG)
    main_frame.pack(fill="both", expand=True)

    # Header
    header = tk.Frame(main_frame, bg=BG)
    header.pack(fill="x", padx=30, pady=(22, 10))

    logo = tk.Label(
        header,
        text="INFOTECHCENTER",
        font=("Arial", 19, "bold"),
        fg=BLUE,
        bg=BG
    )
    logo.pack(side="left")

    version = tk.Label(
        header,
        text="SYSTEM ONLINE",
        font=("Arial", 8, "bold"),
        fg=GREEN,
        bg=BG
    )
    version.pack(side="right", pady=8)

    # Divider
    divider = tk.Frame(
        main_frame,
        bg="#263448",
        height=1
    )
    divider.pack(fill="x", padx=30, pady=8)

    # Welcome card
    welcome_card = tk.Frame(
        main_frame,
        bg=CARD
    )
    welcome_card.pack(
        fill="x",
        padx=30,
        pady=12
    )

    welcome = tk.Label(
        welcome_card,
        text="WELCOME ABOARD",
        font=("Arial", 25, "bold"),
        fg=WHITE,
        bg=CARD
    )
    welcome.pack(pady=(22, 5))

    greeting = tk.Label(
        welcome_card,
        text="Hello, Passenger!",
        font=("Arial", 15, "bold"),
        fg=BLUE,
        bg=CARD
    )
    greeting.pack(pady=5)

    message = tk.Label(
        welcome_card,
        text="Your journey starts here.\n"
             "Your comfort and safety are our priority.\n"
             "Please fasten your seatbelt and enjoy the ride!",
        font=("Arial", 10),
        fg=GRAY,
        bg=CARD,
        justify="center"
    )
    message.pack(pady=(8, 20))

    # Quick access heading
    features_title = tk.Label(
        main_frame,
        text="QUICK ACCESS",
        font=("Arial", 11, "bold"),
        fg=WHITE,
        bg=BG
    )
    features_title.pack(
        anchor="w",
        padx=35,
        pady=(10, 8)
    )

    # Button container
    button_frame = tk.Frame(
        main_frame,
        bg=BG
    )
    button_frame.pack(fill="x", padx=30)

    # Button creation function
    def create_button(parent, text, command):

        button = tk.Button(
            parent,
            text=text,
            font=("Arial", 13, "bold"),
            fg=WHITE,
            bg="#173B58",
            activebackground=BLUE,
            activeforeground=WHITE,
            relief="flat",
            bd=0,
            cursor="hand2",
            height=2,
            command=command
        )

        button.bind(
            "<Enter>",
            lambda event: button.config(bg="#087EAD")
        )

        button.bind(
            "<Leave>",
            lambda event: button.config(bg="#173B58")
        )

        return button

    # Fuel button
    fuel_button = create_button(
        button_frame,
        "FUEL",
        open_fuel
    )

    fuel_button.pack(
        side="left",
        expand=True,
        fill="x",
        padx=(0, 8)
    )

    # Weather button
    weather_button = create_button(
        button_frame,
        "WEATHER",
        open_weather
    )

    weather_button.pack(
        side="left",
        expand=True,
        fill="x",
        padx=(8, 0)
    )

    # Safety message
    footer = tk.Label(
        main_frame,
        text="SAFETY FIRST  |  COMFORT ALWAYS",
        font=("Arial", 9, "bold"),
        fg=GREEN,
        bg=BG
    )
    footer.pack(pady=20)

    # Bottom message
    bottom = tk.Label(
        main_frame,
        text="HAVE A SAFE AND ENJOYABLE RIDE!",
        font=("Arial", 10, "bold"),
        fg=GRAY,
        bg=BG
    )
    bottom.pack(pady=2)


# -----------------------------
# LOADING ANIMATION
# -----------------------------

def load_system(progress=0):

    if progress <= 100:

        progress_bar.config(
            width=int(350 * progress / 100)
        )

        progress_text.config(
            text=f"{progress}%"
        )

        window.after(
            40,
            load_system,
            progress + 2
        )

    else:
        show_welcome_screen()


# -----------------------------
# START APPLICATION
# -----------------------------

load_system()

window.mainloop()
