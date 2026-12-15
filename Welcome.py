
import tkinter as tk
import subprocess
import sys
import os

# Create main window
window = tk.Tk()
window.title("InfoTechCenter")
window.geometry("600x500")
window.configure(bg="#101820")
window.resizable(False, False)


# Open Fuel.py
def open_fuel():
    fuel_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Fuel.py")

    if os.path.exists(fuel_path):
        window.destroy()
        subprocess.Popen([sys.executable, fuel_path])
    else:
        tk.messagebox.showerror(
            "Error",
            "Fuel.py could not be found!"
        )


# Loading screen
loading_title = tk.Label(
    window,
    text="INFOTECHCENTER",
    font=("Arial", 26, "bold"),
    fg="#00BFFF",
    bg="#101820"
)
loading_title.pack(pady=(140, 15))

loading_subtitle = tk.Label(
    window,
    text="INITIALIZING SYSTEM...",
    font=("Arial", 11),
    fg="#AAB7C4",
    bg="#101820"
)
loading_subtitle.pack(pady=10)

# Progress bar background
bar_background = tk.Frame(
    window,
    bg="#303B46",
    width=350,
    height=12
)
bar_background.pack(pady=15)
bar_background.pack_propagate(False)

# Progress bar
progress_bar = tk.Frame(
    bar_background,
    bg="#00BFFF",
    width=0,
    height=12
)
progress_bar.place(x=0, y=0)

progress_text = tk.Label(
    window,
    text="0%",
    font=("Arial", 10),
    fg="white",
    bg="#101820"
)
progress_text.pack(pady=5)


# Loading animation
def load_system(progress=0):
    if progress <= 100:
        progress_bar.config(width=int(350 * progress / 100))
        progress_text.config(text=f"{progress}%")
        window.after(40, load_system, progress + 2)
    else:
        show_welcome_screen()


# Welcome screen
def show_welcome_screen():

    # Clear loading screen
    for widget in window.winfo_children():
        widget.destroy()

    # Welcome message
    welcome = tk.Label(
        window,
        text="WELCOME ABOARD!",
        font=("Arial", 28, "bold"),
        fg="white",
        bg="#101820"
    )
    welcome.pack(pady=(65, 20))

    # Passenger greeting
    greeting = tk.Label(
        window,
        text="Hello, Passenger!",
        font=("Arial", 20, "bold"),
        fg="#00BFFF",
        bg="#101820"
    )
    greeting.pack(pady=15)

    # Information message
    message = tk.Label(
        window,
        text="Thank you for choosing to ride with us.\n\n"
             "Your comfort and safety are our priority.\n"
             "Please fasten your seatbelt before departure.\n\n"
             "Sit back, relax, and enjoy the journey!",
        font=("Arial", 13),
        fg="#D5DDE5",
        bg="#101820",
        justify="center"
    )
    message.pack(pady=15)

    # Safety reminder
    safety = tk.Label(
        window,
        text="SAFETY FIRST  |  COMFORT ALWAYS",
        font=("Arial", 12, "bold"),
        fg="#00FF99",
        bg="#101820"
    )
    safety.pack(pady=12)

    # Fuel button
    fuel_button = tk.Button(
        window,
        text="FUEL",
        font=("Arial", 13, "bold"),
        fg="white",
        bg="#0077A8",
        activebackground="#00BFFF",
        activeforeground="white",
        width=15,
        height=1,
        relief="flat",
        cursor="hand2",
        command=open_fuel
    )
    fuel_button.pack(pady=10)

    # Bottom message
    footer = tk.Label(
        window,
        text="HAVE A SAFE AND ENJOYABLE RIDE!",
        font=("Arial", 13, "bold"),
        fg="white",
        bg="#101820"
    )
    footer.pack(pady=10)


# Start loading
load_system()

# Keep window open
window.mainloop()
