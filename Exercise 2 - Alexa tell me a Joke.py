import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import random

# -------------------- JOKE BOT CLASS --------------------

class JokeBot:
    """Creates a joke application that displays jokes one at a time."""

    def __init__(self, root):
        """Initialises the application window and its starting interface."""

        self.root = root

        # Configure the main application window.
        self.root.title("Alexa tell me a Joke")
        self.root.geometry("600x400")
        self.root.resizable(False, False)
        self.root.iconbitmap("Resources/joke_icon.ico")

        # Load and resize the background image to fit the window.
        self.original_background_image = Image.open("Resources/green background.png")
        self.resized_background = self.original_background_image.resize((600, 400))
        self.background_image = ImageTk.PhotoImage(self.resized_background)

        # Display a confirmation message before closing the application.
        self.root.protocol("WM_DELETE_WINDOW", self.confirm_quit)

        # Create a canvas to display the background image and interface elements.
        self.canvas = tk.Canvas(
            self.root,
            width=600,
            height=400,
            highlightthickness=0,
            bd=0
        )

        self.canvas.place(x=0, y=0, relwidth=1, relheight=1)

        # Display the background image on the canvas.
        self.canvas.create_image(0, 0, image=self.background_image, anchor="nw")

        # Create the button that starts the joke application.
        self.joke_button = tk.Button(
            self.root,
            text="Alexa tell me a Joke",
            font=("tahoma", 15, "bold"),
            width=25,
            pady=10,
            relief="groove",
            bd=8,
            command=self.startJoke
        )

        self.canvas.create_window(300, 200, window=self.joke_button)

    # -------------------- STARTING THE JOKE --------------------

    def startJoke(self):
        """Removes the starting button and displays the first joke."""

        # Remove the starting button from the interface.
        self.joke_button.destroy()

        # Select a random joke from the text file.
        self.getJoke()

        # Display the setup of the selected joke.
        self.setup_text = self.canvas.create_text(
            300, 110,
            text=self.setup,
            fill="black",
            font=("tahoma", 16, "bold"),
            width=500,
            justify="center"
        )

        # Create an initially empty area for the punchline.
        self.punchline_text = self.canvas.create_text(
            300, 190,
            text="",
            fill="black",
            font=("tahoma", 16),
            width=500,
            justify="center"
        )

        # Create a button that reveals the joke's punchline.
        self.punchline_button = tk.Button(
            self.canvas,
            text="Show Punchline",
            font=("Helvetica", 15),
            command=self.showPunchline
        )

        # Create a button that loads another random joke.
        self.next_button = tk.Button(
            self.canvas,
            text="Next Joke",
            font=("Helvetica", 14),
            command=self.nextJoke
        )

        # Create a button that asks for confirmation before quitting.
        self.quit_button = tk.Button(
            self.canvas,
            text="Quit",
            font=("Helvetica", 14),
            command=self.confirm_quit
        )

        # Position the buttons on the canvas.
        self.canvas.create_window(220, 280, window=self.punchline_button, width=150, height=50)
        self.canvas.create_window(380, 280, window=self.next_button, width=150, height=50)
        self.canvas.create_window(300, 330, window=self.quit_button, width=310)

        # ADDED: variables for the drumroll and the emoji burst
        self.drumroll_running = False
        self.burst_items = []

        # ADDED: the punchline button now starts the drumroll first (the drumroll then
        # calls the original showPunchline method when it finishes)
        self.punchline_button.config(command=self.startDrumroll)

    # -------------------- RETRIEVING A JOKE --------------------

    def getJoke(self):
        """Reads the joke file and selects a random joke."""

        # Open the text file and retrieve all its lines.
        with open("Resources/randomJokes.txt", "r") as file:
            jokes = file.readlines()

        # Randomly select one joke from the list.
        selected_joke = random.choice(jokes)

        # Remove unnecessary whitespace and separate the setup from the punchline.
        separate_joke = selected_joke.strip().split("?")

        # Store the setup and punchline separately for later display.
        self.setup = separate_joke[0] + "?"
        self.punchline = separate_joke[1]

    # -------------------- DISPLAYING THE PUNCHLINE --------------------

    def showPunchline(self):
        """Displays the punchline of the currently selected joke."""

        # Update the existing canvas text item with the punchline.
        self.canvas.itemconfig(
            self.punchline_text,
            text=self.punchline
        )

    # -------------------- LOADING THE NEXT JOKE --------------------

    def nextJoke(self):
        """Loads another random joke and resets the punchline display."""

        # Retrieve a new random joke from the text file.
        self.getJoke()

        # Update the setup text with the newly selected joke.
        self.canvas.itemconfig(
            self.setup_text,
            text=self.setup
        )

        # Clear the previous punchline until the user reveals the new one.
        self.canvas.itemconfig(
            self.punchline_text,
            text=""
        )

    # -------------------- ADD DRUMROLL BEFORE THE PUNCHLINE --------------------

    def startDrumroll(self):
        """Plays a short drumroll animation, then reveals the punchline."""

        # Ignore clicks while a drumroll is already playing.
        if self.drumroll_running:
            return

        # Ignore clicks if this joke's punchline is already on screen.
        if self.canvas.itemcget(self.punchline_text, "text") == self.punchline:
            return

        # Lock the buttons so the drumroll cannot be interrupted or repeated.
        self.drumroll_running = True
        self.punchline_button.config(state="disabled")
        self.next_button.config(state="disabled")

        self.playSound("Resources/drumroll.wav")

        # Start the animated dots at step 0.
        self.animateDrumroll(0)

    def animateDrumroll(self, step):
        """Shows a drum and a changing number of dots, one step every 250ms."""

        # 10 steps x 250ms = 2.5 seconds (match this to the length of your sound file).
        if step < 3:
            dots = "." * (step % 3 + 1)
            self.canvas.itemconfig(self.punchline_text, text="🥁 " + dots)
            self.root.after(250, lambda: self.animateDrumroll(step + 1))
        else:
            self.finishDrumroll()

    def finishDrumroll(self):
        """Reveals punchline and launches emoji burst."""

        self.drumroll_running = False

        # Use the original method to show the punchline text.
        self.showPunchline()

        self.emojiBurst()

        # Unlock the buttons again.
        self.punchline_button.config(state="normal")
        self.next_button.config(state="normal")

    # -------------------- EMOJI REACTION BURST --------------------

    def emojiBurst(self):
        """Creates emojis below the window that will fly upwards."""

        emojis = ["😂", "🤣", "😆", "😹", "👏", "🎉"]

        for _ in range(16):
            # Random position below the bottom edge, so they float up into view.
            x = random.randint(30, 570)
            y = random.randint(400, 520)

            # Each emoji gets its own random size and speed.
            size = random.randint(18, 34)
            speed = random.randint(4, 9)

            item = self.canvas.create_text(
                x, y,
                text=random.choice(emojis),
                font=("Segoe UI Emoji", size)
            )

            self.burst_items.append([item, speed])

        self.animateBurst()

    def animateBurst(self):
        """Moves every emoji up a little, removes the ones that leave the top."""

        # Loop over a copy of the list, because we remove items from the real one.
        for pair in self.burst_items[:]:
            item, speed = pair

            # Move up by the emoji's speed and sway slightly left or right.
            self.canvas.move(item, random.randint(-1, 1), -speed)

            # Delete the emoji once it reaches the top of the window.
            if self.canvas.coords(item)[1] < -20:
                self.canvas.delete(item)
                self.burst_items.remove(pair)

        # Keep animating every 30ms until all the emojis are gone.
        if self.burst_items:
            self.root.after(30, self.animateBurst)

    # -------------------- ADD SOUND EFFECT --------------------

    def playSound(self, path):
        """Plays a .wav file without freezing or crashing."""

        try:
            import winsound
            winsound.PlaySound(
                path,
                winsound.SND_FILENAME | winsound.SND_ASYNC | winsound.SND_NODEFAULT
            )
        except Exception:
            # No sound file, or not on Windows: the drumroll just plays silently.
            pass

    # -------------------- QUIT THE APPLICATION --------------------

    def confirm_quit(self):
        """Asks the user for confirmation before closing the application."""

        # Only close the application if the user confirms their decision.
        if messagebox.askyesno("Quit", "Are you sure you want to quit?"):
            self.root.destroy()


# -------------------- RUN APPLICATION --------------------
root = tk.Tk()
app = JokeBot(root)
root.mainloop()
