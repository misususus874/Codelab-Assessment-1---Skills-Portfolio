import random
from tkinter import *
from tkinter import messagebox


class MathsQuiz:

    def __init__(self, root):
        """Initialise the main window and display the difficulty menu."""

        self.root = root

        # Configure the main application window.
        self.root.title("Maths Quiz")
        self.root.geometry("600x400")
        self.root.resizable(False, False)
        self.root.configure(bg="#FFF73D")
        self.root.iconbitmap("Resources/math_icon.ico")

        # Displays a confirmation message before closing the application.
        self.root.protocol("WM_DELETE_WINDOW", self.confirm_quit)

        # -------------------- TITLE SECTION --------------------

        # Create a frame to hold the application title and introduction.
        self.title_frame = Frame(self.root, pady=20, bg="#FFF73D")
        self.title_frame.place(relx=0.5, rely=0.0, anchor="n")

        Label(
            self.title_frame,
            text="Maths Quiz",
            bg="#FFF73D",
            font=("Helvetica", 40, "bold")
        ).pack()

        Label(
            self.title_frame,
            text="See how many questions you get right!",
            bg="#FFF73D",
            font=("Helvetica", 10)
        ).pack()

        # -------------------- DIFFICULTY MENU --------------------

        # Position the difficulty menu in the centre of the window.
        self.menu_frame = Frame(self.root, bg="#FFF73D")
        self.menu_frame.place(relx=0.5, rely=0.6, anchor="center")

        Label(
            self.menu_frame,
            text="Select Difficulty",
            bg="#FFF73D",
            font=("Helvetica", 25, "bold")
        ).grid(row=0, column=0, pady=(0, 10))

        # Each button starts the quiz using the difficulty selected.
        self.b1 = Button(
            self.menu_frame,
            text="Easy",
            font=("Helvetica", 12),
            bg="#ED6145",
            width=18,
            command=lambda: self.selectDifficulty("Easy")
        )
        self.b1.grid(row=1, column=0, pady=5)

        self.b2 = Button(
            self.menu_frame,
            text="Medium",
            font=("Helvetica", 12),
            bg="#509AF2",
            width=18,
            command=lambda: self.selectDifficulty("Medium")
        )
        self.b2.grid(row=2, column=0, pady=5)

        self.b3 = Button(
            self.menu_frame,
            text="Hard",
            font=("Helvetica", 12),
            bg="#67BD33",
            width=18,
            command=lambda: self.selectDifficulty("Hard")
        )
        self.b3.grid(row=3, column=0, pady=5)

    # -------------------- DIFFICULTY SETTINGS --------------------

    def selectDifficulty(self, difficulty):
        """Set the number range according to the selected difficulty."""

        self.difficulty = difficulty

        # Assign a different number range to each difficulty level.
        if self.difficulty == "Easy":
            self.min_num = 1
            self.max_num = 9

        elif self.difficulty == "Medium":
            self.min_num = 10
            self.max_num = 99

        elif self.difficulty == "Hard":
            self.min_num = 100
            self.max_num = 999

        # Start the quiz after the difficulty has been selected.
        self.startQuiz()

    # -------------------- QUIZ SCREEN --------------------

    def startQuiz(self):
        """Create the main quiz interface."""

        # Remove the title and difficulty menu before displaying questions.
        self.title_frame.destroy()
        self.menu_frame.destroy()

        # Initialise the values used to track quiz progress and scoring.
        self.question_number = 0
        self.attempts = 0
        self.total_score = 0

        # Create the main frame that holds the quiz interface.
        self.question_frame = Frame(self.root, bg="#FFF73D")
        self.question_frame.place(
            relx=0, rely=0, relwidth=1, relheight=1
        )

        # Separate the question information from the problem display.
        self.header_frame = Frame(
            self.question_frame, bg="#FFF73D"
        )
        self.header_frame.place(
            relx=0, rely=0, relwidth=1, relheight=0.1
        )

        self.back_button = Button(
            self.question_frame,
            text="← Back",
            font=("Helvetica", 13),
            command=self.displayMenu
        )
        self.back_button.place(
            relx=0.0,
            rely=1.0,
            anchor="sw",
            x=10,
            y=-10
        )

        self.problem_frame = Frame(
            self.question_frame, bg="#FFF73D"
        )
        self.problem_frame.place(
            relx=0.5, rely=0.5, anchor="center"
        )

        # Display the current question number in the top-left corner.
        self.question_num = Label(
            self.header_frame,
            text="Question 1/10",
            font=("Helvetica", 14),
            bg="#FFF73D"
        )
        self.question_num.place(relx=0.0, rely=0.0, anchor="nw")

        # Display the player's current score in the top-right corner.
        self.score_label = Label(
            self.header_frame,
            text="Score: 0",
            font=("Helvetica", 14),
            bg="#FFF73D"
        )
        self.score_label.place(relx=1.0, rely=0.0, anchor="ne")

        # Display the generated maths problem.
        self.problem_label = Label(
            self.problem_frame,
            text="",
            font=("Helvetica", 35, "bold"),
            bg="#FFF73D"
        )
        self.problem_label.pack(pady=20)

        # Allow the player to enter their answer.
        self.answer_entry = Entry(
            self.problem_frame,
            font=("Helvetica", 16),
            justify="center",
            width=15
        )
        self.answer_entry.pack(pady=5)

        # Provide feedback after the player submits an answer.
        self.feedback_label = Label(
            self.problem_frame,
            text="",
            font=("Helvetica", 12),
            bg="#FFF73D"
        )
        self.feedback_label.pack(pady=5)

        # Check the player's answer when the submit button is clicked.
        self.submit_button = Button(
            self.problem_frame,
            text="Submit",
            font=("Helvetica", 12),
            width=18,
            command=self.isCorrect
        )
        self.submit_button.pack(pady=15)

        # Generate and display the first question.
        self.displayProblem()

    # -------------------- QUESTION GENERATION --------------------

    def randomNum(self):
        """Generate a random number within the selected difficulty range."""

        num = random.randint(self.min_num, self.max_num)

        return num

    def decideOperation(self):
        """Randomly select an addition or subtraction operation."""

        operation = random.choice(["+", "-"])

        return operation

    def displayProblem(self):
        """Generate a maths problem and calculate its correct answer."""

        # Generate two random numbers and select an operation.
        self.num1 = self.randomNum()
        self.num2 = self.randomNum()
        self.operation = self.decideOperation()

        # Calculate the answer according to the selected operation.
        if self.operation == "+":
            self.correct_answer = self.num1 + self.num2

        else:
            self.correct_answer = self.num1 - self.num2

        # Update the problem label with the newly generated question.
        self.problem_label.config(
            text=f"{self.num1} {self.operation} {self.num2} = ?"
        )

    # -------------------- ANSWER VALIDATION --------------------

    def isCorrect(self):
        """Validate the player's input and update their score or attempts."""

        # Retrieve the answer entered by the player.
        user_answer = self.answer_entry.get()

        # Convert the input into an integer before comparing answers.
        try:
            user_answer = int(user_answer)

        except ValueError:
            self.feedback_label.config(
                text="Please enter a valid number!"
            )
            return

        # Award points according to the number of attempts used.
        if user_answer == self.correct_answer:

            if self.attempts == 0:
                self.total_score += 10

            else:
                self.total_score += 5

            # Refresh the score displayed on the quiz screen.
            self.score_label.config(
                text=f"Score: {self.total_score}"
            )

            self.nextQuestion()

        else:
            # Give the player one additional attempt after a wrong answer.
            self.attempts += 1

            if self.attempts == 1:
                self.feedback_label.config(
                    text="Wrong answer! You can try one more time."
                )

            else:
                self.nextQuestion()

    # -------------------- QUESTION PROGRESSION --------------------

    def nextQuestion(self):
        """Move to the next question or display the final results."""

        # Check whether the quiz has reached its final question.
        if self.question_number == 10:
            self.displayResults()
            return

        # Update the question counter and reset the attempts for the new question.
        self.question_number += 1

        self.question_num.config(
            text=f"Question {self.question_number}/10"
        )

        self.attempts = 0

        # Clear the previous answer and feedback before displaying another problem.
        self.answer_entry.delete(0, "end")
        self.feedback_label.config(text="")

        self.displayProblem()

    # -------------------- RESULTS SCREEN --------------------

    def displayResults(self):
        """Calculate the player's rank and display their final score."""

        # Remove the quiz interface before showing the results.
        self.question_frame.destroy()

        # Assign a final grade according to the player's score.
        if self.total_score > 90:
            grade = "A+"

        elif self.total_score >= 80:
            grade = "A"

        elif self.total_score >= 70:
            grade = "B"

        elif self.total_score >= 60:
            grade = "C"

        elif self.total_score >= 50:
            grade = "D"

        else:
            grade = "F"

        # Select a colour to represent the player's final rank.
        if self.total_score >= 70:
            rank_colour = "#EB3F3F"

        elif self.total_score >= 50:
            rank_colour = "#3F9BEB"

        else:
            rank_colour = "#52C40E"

        # -------------------- RESULTS DISPLAY --------------------

        # Create a frame to organise the final results.
        self.ending_frame = Frame(self.root, bg="#FFF73D")
        self.ending_frame.place(
            relx=0.5, rely=0.5, anchor="center"
        )

        # Display the completion message.
        Label(
            self.ending_frame,
            text="QUIZ COMPLETE",
            bg="#FFF73D",
            font=("Helvetica", 35, "bold")
        ).pack(pady=(10, 5))

        # Display the total points earned during the quiz.
        Label(
            self.ending_frame,
            text=f"Final Score: {self.total_score}",
            bg="#FFF73D",
            font=("Helvetica", 25)
        ).pack(pady=5)

        # Display the player's final grade using the assigned rank colour.
        Label(
            self.ending_frame,
            text=f"Rank: {grade}",
            fg=rank_colour,
            bg="#FFF73D",
            font=("Helvetica", 30, "bold")
        ).pack(pady=5)

        # Ask whether the player wants to restart or close the application.
        self.retry_frame = Frame(
            self.ending_frame,
            bg="#FFF73D"
        )
        self.retry_frame.pack(pady=5)

        Label(
            self.retry_frame,
            text="Would you like to play again?",
            bg="#FFF73D",
            font=("Helvetica", 15)
        ).pack(pady=5)

        # Keep the retry and quit buttons together in a separate frame.
        self.button_frame = Frame(
            self.retry_frame,
            bg="#FFF73D"
        )
        self.button_frame.pack(pady=(30, 0))

        # Return to the difficulty menu to start another game.
        self.retry_button = Button(
            self.button_frame,
            text="Play Again",
            font=("Helvetica", 12),
            width=18,
            command=self.displayMenu
        )
        self.retry_button.pack(side="left", padx=10)

        # Close the application when the player chooses to quit.
        self.quit_button = Button(
            self.button_frame,
            text="Quit",
            font=("Helvetica", 12),
            width=18,
            command=self.root.destroy
        )
        self.quit_button.pack(side="left", padx=10)

    # -------------------- RESTART MENU --------------------

    def displayMenu(self):
        """Return to the difficulty selection menu."""

        # Remove the quiz screen if the user is returning during a quiz.
        if hasattr(self, "question_frame") and self.question_frame.winfo_exists():
            self.question_frame.destroy()

        # Remove the results screen if the user is replaying after finishing.
        if hasattr(self, "ending_frame") and self.ending_frame.winfo_exists():
            self.ending_frame.destroy()

        # Recreate the application title and introduction.
        self.title_frame = Frame(
            self.root, pady=20, bg="#FFF73D"
        )
        self.title_frame.place(
            relx=0.5, rely=0.0, anchor="n"
        )

        Label(
            self.title_frame,
            text="Maths Quiz",
            bg="#FFF73D",
            font=("Helvetica", 40, "bold")
        ).pack()

        Label(
            self.title_frame,
            text="See how many questions you get right!",
            bg="#FFF73D",
            font=("Helvetica", 10)
        ).pack()

        # Recreate the difficulty selection menu.
        self.menu_frame = Frame(self.root, bg="#FFF73D")
        self.menu_frame.place(
            relx=0.5, rely=0.6, anchor="center"
        )

        Label(
            self.menu_frame,
            text="Select Difficulty",
            bg="#FFF73D",
            font=("Helvetica", 25, "bold")
        ).grid(row=0, column=0, pady=(0, 10))

        self.b1 = Button(
            self.menu_frame,
            text="Easy",
            font=("Helvetica", 12),
            bg="#ED6145",
            width=18,
            command=lambda: self.selectDifficulty("Easy")
        )
        self.b1.grid(row=1, column=0, pady=5)

        self.b2 = Button(
            self.menu_frame,
            text="Medium",
            font=("Helvetica", 12),
            bg="#509AF2",
            width=18,
            command=lambda: self.selectDifficulty("Medium")
        )
        self.b2.grid(row=2, column=0, pady=5)

        self.b3 = Button(
            self.menu_frame,
            text="Hard",
            font=("Helvetica", 12),
            bg="#67BD33",
            width=18,
            command=lambda: self.selectDifficulty("Hard")
        )
        self.b3.grid(row=3, column=0, pady=5)

    # -------------------- QUIT THE APPLICATION --------------------

    def confirm_quit(self):
        """Ask the player to confirm before closing the application."""

        if messagebox.askyesno(
            "Quit",
            "Are you sure you want to quit?"
        ):
            self.root.destroy()


# -------------------- RUN APPLICATION --------------------

root = Tk()
app = MathsQuiz(root)
root.mainloop()