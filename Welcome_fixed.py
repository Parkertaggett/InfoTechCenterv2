
import tkinter as tk
from tkinter import messagebox

# Import your other pages
from Fuel import show_fuel
from Weather import show_weather


# =====================================
# MAIN WINDOW
# =====================================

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


# =====================================
# LOADING SCREEN
# =====================================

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

bar_background = tk.Frame(
    loading_frame,
    bg="#263448",
    width=350,
    height=10
)
bar_background.pack(pady=15)
bar_background.pack_propagate(False)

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


# =====================================
# PAGE CONTAINER
# =====================================

page_container = tk.Frame(window, bg=BG)


def clear_page():
    for widget in page_container.winfo_children():
        widget.destroy()


# =====================================
# NAVIGATION
# =====================================

def show_fuel_page():
    clear_page()

    fuel_page = show_fuel(page_container, show_welcome_screen)
    fuel_page.pack(fill="both", expand=True)


def show_weather_page():
    clear_page()

    weather_page = show_weather(page_container, show_welcome_screen)
    weather_page.pack(fill="both", expand=True)


# =====================================
# BUTTON DESIGN
# =====================================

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


# =====================================
# WELCOME SCREEN
# =====================================

def show_welcome_screen():

    global loading_frame

    # Destroy loading screen only once
    if loading_frame is not None:
        loading_frame.destroy()
        loading_frame = None

    # Clear the previous page
    clear_page()

    # Display main page container
    page_container.pack(fill="both", expand=True)

    main_frame = tk.Frame(
        page_container,
        bg=BG
    )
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
    tk.Frame(
        main_frame,
        bg="#263448",
        height=1
    ).pack(fill="x", padx=30, pady=8)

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

    tk.Label(
        welcome_card,
        text="WELCOME ABOARD",
        font=("Arial", 25, "bold"),
        fg=WHITE,
        bg=CARD
    ).pack(pady=(22, 5))

    tk.Label(
        welcome_card,
        text="Hello, Passenger!",
        font=("Arial", 15, "bold"),
        fg=BLUE,
        bg=CARD
    ).pack(pady=5)

    tk.Label(
        welcome_card,
        text="Your journey starts here.\n"
             "Your comfort and safety are our priority.\n"
             "Please fasten your seatbelt and enjoy the ride!",
        font=("Arial", 10),
        fg=GRAY,
        bg=CARD,
        justify="center"
    ).pack(pady=(8, 20))

    # Quick access
    tk.Label(
        main_frame,
        text="QUICK ACCESS",
        font=("Arial", 11, "bold"),
        fg=WHITE,
        bg=BG
    ).pack(
        anchor="w",
        padx=35,
        pady=(10, 8)
    )

    button_frame = tk.Frame(main_frame, bg=BG)
    button_frame.pack(fill="x", padx=30)

    # Fuel button
    fuel_button = create_button(
        button_frame,
        "FUEL",
        show_fuel_page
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
        show_weather_page
    )

    weather_button.pack(
        side="left",
        expand=True,
        fill="x",
        padx=(8, 0)
    )

    # Footer
    tk.Label(
        main_frame,
        text="SAFETY FIRST  |  COMFORT ALWAYS",
        font=("Arial", 9, "bold"),
        fg=GREEN,
        bg=BG
    ).pack(pady=20)

    tk.Label(
        main_frame,
        text="HAVE A SAFE AND ENJOYABLE RIDE!",
        font=("Arial", 10, "bold"),
        fg=GRAY,
        bg=BG
    ).pack(pady=2)


# =====================================
# LOADING ANIMATION
# =====================================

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


# =====================================
# START APPLICATION
# =====================================

load_system()

window.mainloop()
