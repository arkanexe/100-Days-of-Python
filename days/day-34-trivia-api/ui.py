# TODO (Milestone 3): Build the Tkinter `QuizInterface` class here.
#
# Checklist:
# 1. Import `tkinter as tk` (or needed widgets), `Path` from `pathlib`,
#    and `QuizBrain` from `quiz_brain`.
# 2. Define `class QuizInterface:` with `def __init__(self, quiz_brain: QuizBrain):`
#    (notice the type hint — VS Code / Pylance will autocomplete `self.quiz.*`!).
# 3. Build the window (`title("Quizzler")`, `config(padx=20, pady=20, bg=THEME_COLOR)`):
#    - Score label at row 0, col 1 (`fg="white"`, `bg=THEME_COLOR`).
#    - White Canvas (300x250) at row 1, col 0, `columnspan=2`, `pady=50`,
#      with a centered text item (`width=280`, font `("Arial", 20, "italic")`).
#    - True & False Buttons at row 2, cols 0 and 1 using `images/true.png`
#      and `images/false.png` (keep image refs on `self.` so Tkinter doesn't
#      garbage-collect them!).
# 4. Implement:
#    - `get_next_question(self)` -> reset canvas bg to `"white"`, check
#      `self.quiz.still_has_questions()`, update score label + canvas text;
#      when finished, show an end message and disable both buttons (`state="disabled"`).
#    - `true_pressed(self)` and `false_pressed(self)` -> call `self.quiz.check_answer(...)`
#      and pass the returned `bool` to `self.give_feedback(is_right)`.
#    - `give_feedback(self, is_right: bool)` -> flash canvas `"green"` or `"red"`,
#      then schedule `self.window.after(1000, self.get_next_question)`.
# 5. Call `self.get_next_question()` and `self.window.mainloop()` at the end of `__init__`.

THEME_COLOR = "#375362"
FONT = ("Arial", 20, "italic")

from tkinter import *  # type: ignore

from quiz_brain import QuizBrain


class QuizInterface:
    def __init__(self, quiz: QuizBrain):
        self.quiz = quiz

        self.window = Tk()
        self.window.title("Quizzler")
        self.window.config(bg=THEME_COLOR, padx=20, pady=20)

        self.score_board = Label(text="Score: 0", fg="white", bg=THEME_COLOR)
        self.score_board.grid(column=1, row=0)

        self.answer_board = Canvas(
            height=250, background="white", width=300, highlightthickness=0
        )
        self.question_text = self.answer_board.create_text(
            150, 125, width=280, text="...", fill=THEME_COLOR, font=FONT
        )
        self.answer_board.grid(column=0, columnspan=2, row=1, pady=50)

        self.right_img = PhotoImage(file="images/true.png")
        self.right = Button(
            image=self.right_img,
            highlightthickness=0,
            bd=0,
            bg=THEME_COLOR,
            activebackground=THEME_COLOR,
            command=self.right_answer,
        )

        self.right.grid(column=0, row=2)

        self.wrong_img = PhotoImage(file="images/false.png")
        self.wrong = Button(
            image=self.wrong_img,
            highlightthickness=0,
            bd=0,
            bg=THEME_COLOR,
            activebackground=THEME_COLOR,
            command=self.wrong_answer,
        )

        self.wrong.grid(column=1, row=2)

        self.get_next_question()
        self.window.mainloop()

    def get_next_question(self):
        self.answer_board.config(bg="white")
        self.score_board.config(text=f"Score: {self.quiz.score}")

        if self.quiz.still_has_questions():
            self.normal()
            q_text = self.quiz.next_question()
            self.answer_board.itemconfig(self.question_text, text=q_text)
        else:
            self.answer_board.itemconfig(self.question_text, text="You've reached the end of the quiz")
            self.wrong.config(state="disabled")
            self.right.config(state="disabled")

    def right_answer(self):
        is_right = self.quiz.check_answer("True")
        self.give_feedback(is_right)
        self.lock()

    def wrong_answer(self):
        is_wrong = self.quiz.check_answer("False")
        self.give_feedback(is_wrong)
        self.lock()

    def give_feedback(self, is_right:bool):
        if is_right:
            self.answer_board.config(bg="green")
        else:
            self.answer_board.config(bg="red")
        self.window.after(1000, self.get_next_question)

    def lock(self):
        self.right.config(state="disabled")
        self.wrong.config(state="disabled")

    def normal(self):
        self.right.config(state="normal")
        self.wrong.config(state="normal")
