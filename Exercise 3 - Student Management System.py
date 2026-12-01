from tkinter import *
from tkinter import ttk, messagebox

# -------------------- STUDENT RECORDS TEXT FILE --------------------

# Location of the file containing the student records.
DATA_FILE = "Resources/studentMarks.txt"

# -------------------- STUDENT MANAGER CLASS --------------------

class StudentManager:
    """Manages student records, marks, grades and the application interface."""

    def __init__(self, root):
        """Initialises the application window and dashboard."""

        self.root = root

        # Configure the main application window.
        self.root.title("Student Manager")
        self.root.resizable(False, False)
        self.root.iconbitmap("Resources/student_system.ico")
        self.root.configure(bg="#F4F6FB")
        self.root.geometry("1000x650")

        # Ask for confirmation before closing the application.
        self.root.protocol("WM_DELETE_WINDOW", self.confirm_quit)

        # Load student records from the text file.
        self.students = self.load_students()

        # -------------------- DASHBOARD HEADER --------------------

        self.header_frame = Frame(self.root, bg="#F4F6FB")
        self.header_frame.place(relx=0.5, rely=0.05, anchor="n")

        self.header_canvas = Canvas(
            self.header_frame,
            width=920,
            height=150,
            bg="#F4F6FB",
            highlightthickness=0
        )
        self.header_canvas.pack()

        # Draw the rounded header background.
        self.round_header(
            self.header_canvas, 0, 0, 920, 150, 40,
            fill="#4F6BED", outline=""
        )

        # Display the dashboard title and welcome message.
        self.header_canvas.create_text(
            40, 58,
            text="Dashboard",
            anchor="w",
            font=("Helvetica", 28, "bold"),
            fill="white"
        )

        self.header_canvas.create_text(
            40, 102,
            text="Welcome to Student Manager",
            anchor="w",
            font=("Helvetica", 13),
            fill="#DDE4FF"
        )

        # Display the teacher's name and role.
        self.header_canvas.create_text(
            780, 62,
            text="Ms. Mary",
            anchor="e",
            font=("Helvetica", 16, "bold"),
            fill="white"
        )

        self.header_canvas.create_text(
            780, 90,
            text="Teacher",
            anchor="e",
            font=("Helvetica", 11),
            fill="#DDE4FF"
        )

        # Draw a simple profile icon.
        self.header_canvas.create_oval(
            800, 35, 880, 115,
            fill="white",
            outline=""
        )

        self.header_canvas.create_oval(
            829, 54, 851, 76,
            fill="#4F6BED",
            outline=""
        )

        self.header_canvas.create_arc(
            820, 82, 860, 122,
            start=0,
            extent=180,
            style=PIESLICE,
            fill="#4F6BED",
            outline=""
        )

        # -------------------- DASHBOARD CARDS --------------------

        # Create a frame to hold the dashboard cards.
        self.cards_frame = Frame(self.root, bg="#F4F6FB")

        self.cards_frame.place(
            relx=0.5,
            rely=0.36,
            anchor="n",
            relwidth=0.92
        )

        # Give both card columns equal space.
        self.cards_frame.grid_columnconfigure(
            0, weight=1, uniform="cards"
        )

        self.cards_frame.grid_columnconfigure(
            1, weight=1, uniform="cards"
        )

        # Create the Student Records card.
        self.records_card = self.create_card(
            self.cards_frame,
            "📋",
            "Student Records",
            self.open_records
        )

        self.records_card.grid(
            row=0,
            column=0,
            padx=(0, 20),
            sticky="ew"
        )

        # Create the Total Students card.
        self.total_card = self.create_card(
            self.cards_frame,
            "👥",
            "Total Students"
        )

        self.total_card.grid(
            row=0,
            column=1,
            padx=(20, 0),
            sticky="ew"
        )

        # Display the current number of students on the second card.
        self.total_number = self.total_card.create_text(
            200, 180,
            text=str(len(self.students)),
            font=("Helvetica", 28, "bold"),
            fill="#4F6BED"
        )

        # Reposition student count when card changes size
        def update_total_number(event):
            self.total_card.coords(
                self.total_number,
                event.width / 2,
                180
            )

            # Make sure the student number stays above the card background.
            self.total_card.tag_raise(self.total_number)

        self.total_card.bind(
            "<Configure>",
            update_total_number,
            add="+"
        )

        # Build the student records interface.
        self.build_records_screen()

    # ==================================================
    # STUDENT DATA MANAGEMENT
    # ==================================================

    def make_student(self, code, name, marks, exam):
        """Creates a student dictionary and calculates their results."""

        # Calculate the total coursework marks.
        coursework = sum(marks)

        # Calculate the overall percentage using the maximum of 160 marks.
        percent = (coursework + exam) / 160 * 100

        # Return all student information in a dictionary.
        return {
            "code": code,
            "name": name,
            "marks": marks,
            "coursework": coursework,
            "exam": exam,
            "percent": percent,
            "grade": self.get_grade(percent)
        }

    def load_students(self):
        """Reads student records from the text file and validates them."""

        students = []

        try:
            # Open the student file for reading.
            with open(DATA_FILE, "r", encoding="utf-8") as file:

                # Skip the first line, which stores the number of students.
                file.readline()

                # Read each remaining line and keep track of its line number.
                for line_number, line in enumerate(file, start=2):

                    # Ignore empty lines in the file.
                    if not line.strip():
                        continue

                    # Separate the student details using commas.
                    parts = line.strip().split(",")

                    # Check that each record contains exactly six values.
                    if len(parts) != 6:
                        messagebox.showwarning(
                            "Invalid record",
                            f"Line {line_number} does not contain six values."
                        )
                        continue

                    # Convert the numerical values into integers.
                    try:
                        id = int(parts[0])
                        name = parts[1].strip()

                        marks = [
                            int(parts[2]),
                            int(parts[3]),
                            int(parts[4])
                        ]

                        exam = int(parts[5])

                    except ValueError:
                        messagebox.showwarning(
                            "Invalid record",
                            f"Line {line_number} contains invalid numbers."
                        )
                        continue

                    # Validate the student details and mark ranges.
                    if (
                        not 1000 <= id <= 9999
                        or not name
                        or any(mark < 0 or mark > 20 for mark in marks)
                        or not 0 <= exam <= 100
                    ):
                        messagebox.showwarning(
                            "Invalid record",
                            f"Line {line_number} contains values outside the allowed range."
                        )
                        continue

                    # Create the student dictionary and add it to the list.
                    students.append(
                        self.make_student(id, name, marks, exam)
                    )

        # Handle cases where the student file cannot be found.
        except FileNotFoundError:
            messagebox.showerror(
                "File not found",
                f"Could not find {DATA_FILE}.\n"
                "Make sure the Resources folder is beside your Python file."
            )

        # Handle other errors that may occur when reading the file.
        except OSError as error:
            messagebox.showerror(
                "File error",
                f"Could not read the student file:\n{error}"
            )

        return students

    def save_students(self):
        """Saves all current student records to the text file."""

        try:
            # Open the file in write mode to replace its previous contents.
            with open(DATA_FILE, "w", encoding="utf-8") as file:

                # Store the total number of students on the first line.
                file.write(str(len(self.students)) + "\n")

                # Write each student's details on a separate line.
                for student in self.students:

                    marks = student["marks"]

                    file.write(
                        f'{student["code"]},{student["name"]},'
                        f'{marks[0]},{marks[1]},{marks[2]},'
                        f'{student["exam"]}\n'
                    )

            return True

        # Display an error if the records cannot be saved.
        except OSError as error:
            messagebox.showerror(
                "File error",
                f"Could not save the student records:\n{error}"
            )
            return False

    def get_grade(self, percent):
        """Returns a letter grade based on the student's percentage."""

        if percent >= 70:
            return "A"

        elif percent >= 60:
            return "B"

        elif percent >= 50:
            return "C"

        elif percent >= 40:
            return "D"

        else:
            return "F"

    # ==================================================
    # STUDENT RECORDS SCREEN
    # ==================================================

    def build_records_screen(self):
        """Creates the interface used to view and manage student records."""

        self.records_frame = Frame(
            self.root,
            bg="#F4F6FB"
        )

        # -------------------- NAVIGATION AND TITLE --------------------

        # Return to the dashboard.
        Button(
            self.records_frame,
            text="← Back",
            font=("Helvetica", 11),
            command=self.close_records
        ).place(x=40, y=28)

        # Display the records screen title.
        Label(
            self.records_frame,
            text="Student Records",
            bg="#F4F6FB",
            font=("Helvetica", 24, "bold")
        ).place(relx=0.5, y=20, anchor="n")

        # -------------------- SEARCH SECTION --------------------

        self.search_frame = Frame(
            self.records_frame,
            bg="#F4F6FB"
        )

        self.search_frame.place(x=70, y=100, anchor="w")

        Label(
            self.search_frame,
            text="Search:",
            bg="#F4F6FB",
            font=("Helvetica", 11)
        ).grid(row=0, column=0, padx=5)

        # Entry widget for searching by student name or number.
        self.search_entry = Entry(
            self.search_frame,
            width=20,
            font=("Helvetica", 11)
        )

        self.search_entry.grid(row=0, column=1, padx=5)

        # Allow the user to search by pressing Enter.
        self.search_entry.bind(
            "<Return>",
            lambda event: self.search_students()
        )

        Button(
            self.search_frame,
            text="Search",
            font=("Helvetica", 11),
            width=8,
            command=self.search_students
        ).grid(row=0, column=2, padx=5)

        # -------------------- SORT SECTION --------------------

        # Connect the displayed sorting options to dictionary keys.
        self.sort_options = {
            "Name": "name",
            "Student Number": "code",
            "Coursework": "coursework",
            "Exam": "exam",
            "Overall %": "percent"
        }

        self.sort_frame = Frame(
            self.records_frame,
            bg="#F4F6FB"
        )

        self.sort_frame.place(x=925, y=100, anchor="e")

        Label(
            self.sort_frame,
            text="Sort by:",
            bg="#F4F6FB",
            font=("Helvetica", 11)
        ).grid(row=0, column=0, padx=5)

        # Allow the user to select which student detail to sort by.
        self.sort_by = ttk.Combobox(
            self.sort_frame,
            values=list(self.sort_options.keys()),
            state="readonly",
            width=16
        )

        self.sort_by.current(0)
        self.sort_by.grid(row=0, column=1, padx=5)

        Label(
            self.sort_frame,
            text="Order:",
            bg="#F4F6FB",
            font=("Helvetica", 11)
        ).grid(row=0, column=2, padx=5)

        # Allow the user to choose ascending or descending order.
        self.sort_order = ttk.Combobox(
            self.sort_frame,
            values=["Ascending", "Descending"],
            state="readonly",
            width=12
        )

        self.sort_order.current(0)
        self.sort_order.grid(row=0, column=3, padx=5)

        Button(
            self.sort_frame,
            text="Sort",
            font=("Helvetica", 11),
            width=8,
            command=self.sort_students
        ).grid(row=0, column=4, padx=10)

        # -------------------- TABLE STYLE --------------------

        style = ttk.Style()

        style.configure(
            "Treeview",
            rowheight=28,
            font=("Helvetica", 11)
        )

        style.configure(
            "Treeview.Heading",
            font=("Helvetica", 11, "bold")
        )

        # -------------------- STUDENT TABLE --------------------

        self.table_frame = Frame(
            self.records_frame,
            bg="#F4F6FB"
        )

        self.table_frame.place(relx=0.5, y=135, anchor="n")

        # Define the internal identifiers for each table column.
        columns = (
            "name",
            "code",
            "coursework",
            "exam",
            "percent",
            "grade"
        )

        self.tree = ttk.Treeview(
            self.table_frame,
            columns=columns,
            show="headings",
            height=11
        )

        headings = [
            "Student Name",
            "Student Number",
            "Coursework (/60)",
            "Exam (/100)",
            "Overall %",
            "Grade"
        ]

        widths = [230, 140, 150, 110, 110, 80]

        # Configure each column using its heading and width.
        for column, heading, width in zip(columns, headings, widths):

            self.tree.heading(column, text=heading)

            # Align student names to the left and other values to the centre.
            self.tree.column(
                column,
                width=width,
                anchor=W if column == "name" else CENTER
            )

        # -------------------- TABLE SCROLLBAR --------------------

        scrollbar = ttk.Scrollbar(
            self.table_frame,
            orient=VERTICAL,
            command=self.tree.yview
        )

        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.pack(side=LEFT)
        scrollbar.pack(side=RIGHT, fill=Y)

        # -------------------- CLASS SUMMARY --------------------

        self.summary_label = Label(
            self.records_frame,
            bg="#F4F6FB",
            font=("Helvetica", 12, "bold")
        )

        self.summary_label.place(relx=0.5, y=535, anchor="n")

        # -------------------- STUDENT MANAGEMENT BUTTONS --------------------

        self.button_frame = Frame(
            self.records_frame,
            bg="#F4F6FB"
        )

        self.button_frame.place(relx=0.5, y=585, anchor="n")

        # Open the form for adding a new student.
        Button(
            self.button_frame,
            text="+ Add Student",
            font=("Helvetica", 11),
            width=15,
            command=self.add_student
        ).grid(row=0, column=0, padx=10)

        # Open the form for updating the selected student.
        Button(
            self.button_frame,
            text="Update Selected",
            font=("Helvetica", 11),
            width=15,
            command=self.update_student
        ).grid(row=0, column=1, padx=10)

        # Remove the selected student from the records.
        Button(
            self.button_frame,
            text="Delete Selected",
            font=("Helvetica", 11),
            width=15,
            command=self.delete_student
        ).grid(row=0, column=2, padx=10)

        # Display all student records when the screen is first built.
        self.show_students()

    # ==================================================
    # DISPLAYING STUDENT RECORDS
    # ==================================================

    def show_students(self, students=None):
        """Displays student information in the table and updates the summary."""

        # Use the complete student list if no filtered list is provided.
        if students is None:
            students = self.students

        # Remove existing rows before inserting updated information.
        for row in self.tree.get_children():
            self.tree.delete(row)

        # Insert each student into the table.
        for student in students:

            self.tree.insert(
                "",
                END,
                values=(
                    student["name"],
                    student["code"],
                    student["coursework"],
                    student["exam"],
                    f'{student["percent"]:.1f}%',
                    student["grade"]
                )
            )

        # Calculate the total number of students.
        count = len(self.students)

        # Calculate the class average if there are students in the list.
        if count > 0:

            average = sum(
                student["percent"]
                for student in self.students
            ) / count

        else:
            average = 0

        # Update the summary displayed below the table.
        self.summary_label.config(
            text=f"Number of students: {count}     "
                 f"Average percentage: {average:.1f}%"
        )

        # Update the student count displayed on the dashboard card.
        self.total_card.itemconfig(
            self.total_number,
            text=str(count)
        )

    # ==================================================
    # SEARCHING AND SORTING STUDENTS
    # ==================================================

    def search_students(self):
        """Finds students whose names or numbers match the search input."""

        # Retrieve the search input and standardise it for comparison.
        text = self.search_entry.get().strip().lower()

        results = []

        # Check each student for a matching name or student number.
        for student in self.students:

            if (
                text in student["name"].lower()
                or text in str(student["code"])
            ):

                results.append(student)

        # Display only the matching student records.
        self.show_students(results)

    def clear_search(self):
        """Clears the search field and restores the complete student list."""

        self.search_entry.delete(0, END)
        self.show_students()

    def sort_students(self):
        """Sorts student records using the selected category and order."""

        # Retrieve the dictionary key associated with the selected option.
        key = self.sort_options[self.sort_by.get()]

        # Determine whether the records should be sorted in reverse order.
        reverse = self.sort_order.get() == "Descending"

        # Sort student names alphabetically.
        if key == "name":

            self.students.sort(
                key=lambda student: student["name"].lower(),
                reverse=reverse
            )

        # Sort numerical values using their corresponding dictionary keys.
        else:

            self.students.sort(
                key=lambda student: student[key],
                reverse=reverse
            )

        # Clear any previous search and display the sorted records.
        self.clear_search()

    # ==================================================
    # SELECTING A STUDENT
    # ==================================================

    def get_selected_student(self):
        """Returns the student currently selected in the table."""

        # Retrieve the selected table row.
        selected = self.tree.selection()

        # Check whether the user has selected a student.
        if not selected:

            messagebox.showinfo(
                "No student selected",
                "Please click a student in the table first."
            )

            return None

        # Retrieve the values stored in the selected row.
        selected_values = self.tree.item(selected[0])["values"]

        # The student number is stored in the second column.
        code = int(selected_values[1])

        # Find and return the matching student dictionary.
        for student in self.students:

            if student["code"] == code:
                return student

        return None

    # ==================================================
    # ADDING A STUDENT
    # ==================================================

    def add_student(self):
        """Opens an empty form for entering a new student."""

        self.open_student_form()

    # ==================================================
    # UPDATING A STUDENT
    # ==================================================

    def update_student(self):
        """Opens the form containing the selected student's existing details."""

        student = self.get_selected_student()

        # Only open the form if a student has been selected.
        if student is not None:
            self.open_student_form(student)

    # ==================================================
    # DELETING A STUDENT
    # ==================================================

    def delete_student(self):
        """Deletes the selected student after receiving confirmation."""

        student = self.get_selected_student()

        # Stop if no student has been selected.
        if student is None:
            return

        # Ask the user to confirm the deletion.
        answer = messagebox.askyesno(
            "Delete student",
            f'Delete {student["name"]} ({student["code"]})?'
        )

        if answer:

            # Remove the selected student from the list.
            self.students.remove(student)

            # Save the updated records and refresh the table.
            if self.save_students():
                self.clear_search()

    # ==================================================
    # ADD / UPDATE STUDENT FORM
    # ==================================================

    def open_student_form(self, student=None):
        """Creates a form for adding a new student or updating an existing one."""

        form = Toplevel(self.root)

        # Set the form title depending on the operation.
        form.title(
            "Update Student" if student else "Add Student"
        )

        form.geometry("390x390")
        form.resizable(False, False)
        form.configure(bg="#F4F6FB")

        # Keep the form associated with the main application window.
        form.transient(self.root)
        form.grab_set()

        # Define the labels for each student information field.
        labels = [
            "Student Number",
            "Student Name",
            "Course Mark 1 (/20)",
            "Course Mark 2 (/20)",
            "Course Mark 3 (/20)",
            "Exam Mark (/100)"
        ]

        entries = []

        # Create a label and entry field for each student detail.
        for i, text in enumerate(labels):

            Label(
                form,
                text=text,
                bg="#F4F6FB",
                font=("Helvetica", 11)
            ).grid(
                row=i,
                column=0,
                padx=15,
                pady=9,
                sticky="w"
            )

            entry = Entry(
                form,
                width=20,
                font=("Helvetica", 11)
            )

            entry.grid(
                row=i,
                column=1,
                padx=10,
                pady=9
            )

            # Store each entry so its value can be retrieved later.
            entries.append(entry)

        # Fill the fields with existing information when updating a student.
        if student is not None:

            values = [
                student["code"],
                student["name"],
                student["marks"][0],
                student["marks"][1],
                student["marks"][2],
                student["exam"]
            ]

            for entry, value in zip(entries, values):
                entry.insert(0, str(value))

        # Save the information entered into the form.
        Button(
            form,
            text="Save",
            font=("Helvetica", 11),
            width=12,
            command=lambda: self.save_form(
                form, entries, student
            )
        ).grid(
            row=6,
            column=0,
            columnspan=2,
            pady=18
        )

    # ==================================================
    # SAVING STUDENT FORM INFORMATION
    # ==================================================

    def save_form(self, form, entries, student):
        """Validates the form information and saves the student record."""

        # Retrieve the values from all entry fields.
        values = [
            entry.get().strip()
            for entry in entries
        ]

        code_text, name, mark1, mark2, mark3, exam_text = values

        # Convert numerical input into integers.
        try:
            code = int(code_text)

            marks = [
                int(mark1),
                int(mark2),
                int(mark3)
            ]

            exam = int(exam_text)

        except ValueError:

            messagebox.showerror(
                "Invalid input",
                "Student number and marks must be whole numbers.",
                parent=form
            )

            return

        # -------------------- INPUT VALIDATION --------------------

        error = ""

        # Check that the student number has four digits.
        if not 1000 <= code <= 9999:

            error = "Student number must be between 1000 and 9999."

        # Check that the student name is not empty or comma-separated.
        elif name == "" or "," in name:

            error = "Name cannot be empty or contain a comma."

        # Checks all coursework marks are within the allowed range.
        elif any(mark < 0 or mark > 20 for mark in marks):

            error = "Course marks must be between 0 and 20."

        # Check that the exam mark is within the allowed range.
        elif not 0 <= exam <= 100:

            error = "Exam mark must be between 0 and 100."

        # Prevent two students from having the same student number.
        elif any(
            existing["code"] == code and existing is not student
            for existing in self.students
        ):

            error = "That student number is already used."

        # Display error message if any validation check fails.
        if error:

            messagebox.showerror(
                "Invalid input",
                error,
                parent=form
            )

            return

        # -------------------- CREATE STUDENT RECORD --------------------

        # Calculate the student's coursework total, percentage and grade.
        new_student = self.make_student(
            code, name, marks, exam
        )

        # Add a new student if the form was opened in add mode.
        if student is None:

            self.students.append(new_student)

        # Otherwise, update the existing student's information.
        else:

            student.update(new_student)

        # Save the changes and refresh the records screen.
        if self.save_students():

            form.destroy()
            self.clear_search()

    # ==================================================
    # SCREEN NAVIGATION
    # ==================================================

    def open_records(self):
        """Displays the student records screen."""

        self.records_frame.place(
            x=0,
            y=0,
            relwidth=1,
            relheight=1
        )

        # Bring the records screen above the dashboard.
        self.records_frame.lift()

        # Refresh the student information.
        self.show_students()

    def close_records(self):
        """Hides the student records screen and returns to the dashboard."""

        self.records_frame.place_forget()

    # ==================================================
    # DASHBOARD CARD HELPERS
    # ==================================================

    def create_card(self, parent, emoji, title, command=None):
        """Creates a rounded dashboard card with an icon and title."""

        card_width = 400
        card_height = 300

        card = Canvas(
            parent,
            width=card_width,
            height=card_height,
            bg="#F4F6FB",
            highlightthickness=0
        )

        # Redraw the card whenever its dimensions change.
        def draw_card(event=None):

            # Use the current dimensions instead of the original dimensions.
            actual_width = event.width if event else card.winfo_width()
            actual_height = event.height if event else card.winfo_height()

            # Remove the previous drawings before creating the updated card.
            card.delete("card_background")
            card.delete("card_text")

            # Draw the rounded white card background.
            self.round_header(
                card,
                0, 0,
                actual_width,
                actual_height,
                40,
                fill="white",
                outline="",
                tags="card_background"
            )

            # Display the card icon.
            card.create_text(
                actual_width / 2, 110,
                text=emoji,
                font=("Segoe UI Emoji", 56),
                tags="card_text"
            )

            # Display the card title.
            card.create_text(
                actual_width / 2, 255,
                text=title,
                font=("Helvetica", 16, "bold"),
                fill="#2D3250",
                tags="card_text"
            )

        # Redraw the card when Tkinter reports a size change.
        card.bind("<Configure>", draw_card)

        # Add click and hover interactions to clickable cards.
        if command:

            card.config(cursor="hand2")

            # Open the associated screen when the card is clicked.
            card.bind(
                "<Button-1>",
                lambda event: command()
            )

            # Change the background colour when the mouse enters the card.
            card.bind(
                "<Enter>",
                lambda event: card.itemconfig(
                    "card_background", fill="#E8ECFF"
                )
            )

            # Restore the original colour when the mouse leaves the card.
            card.bind(
                "<Leave>",
                lambda event: card.itemconfig(
                    "card_background", fill="white"
                )
            )

        return card

    def round_header(self, canvas, x1, y1, x2, y2, radius, **kwargs):
        """Draws a rounded rectangle using a smooth Canvas polygon."""

        # Prevent the radius from exceeding half the rectangle's dimensions.
        radius = min(
            radius,
            (x2 - x1) / 2,
            (y2 - y1) / 2
        )

        # Define the coordinates used to create the rounded corners.
        points = [
            x1 + radius, y1,
            x2 - radius, y1,
            x2, y1,
            x2, y1 + radius,

            x2, y2 - radius,
            x2, y2,
            x2 - radius, y2,

            x1 + radius, y2,
            x1, y2,
            x1, y2 - radius,

            x1, y1 + radius,
            x1, y1
        ]

        # Draw the polygon with smooth edges and return its canvas ID.
        return canvas.create_polygon(
            points,
            smooth=True,
            splinesteps=36,
            **kwargs
        )

    # ==================================================
    # QUITTING THE APPLICATION
    # ==================================================

    def confirm_quit(self):
        """Asks the user to confirm before closing the application."""

        if messagebox.askyesno(
            "Quit",
            "Are you sure you want to quit?"
        ):

            self.root.destroy()


# ==================================================
# RUN APPLICATION
# ==================================================
root = Tk()
app = StudentManager(root)
root.mainloop()
