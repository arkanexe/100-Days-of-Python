# TODO (Milestone 2):
# 1. Import `html` from the standard library and use `html.unescape(...)`
#    so entities like `&quot;` and `&#039;` render cleanly.
# 2. Add Python type hints to `__init__`, `still_has_questions`, `next_question`,
#    and `check_answer` (e.g., `-> bool`, `-> str`).
#
# TODO (Milestone 3 — when wiring the Tkinter GUI):
# 3. Refactor `next_question()` to RETURN the formatted question string instead
#    of calling `input()`.
# 4. Refactor `check_answer(self, user_answer: str) -> bool` to RETURN `True`
#    or `False` instead of printing to the console.

import html

from question_model import Question


class QuizBrain:
    def __init__(self, q_list: list[Question]):
        self.question_number = 0
        self.score = 0
        self.question_list = q_list
        self.current_question : Question | None = None

    def still_has_questions(self) -> bool:
        return self.question_number < len(self.question_list)

    def next_question(self) -> str:
        self.current_question = self.question_list[self.question_number]
        self.question_number += 1
        q_text = html.unescape(self.current_question.text)
        return (f"Q.{self.question_number}: {q_text}")

    def check_answer(self, user_answer:str) -> bool:
        assert self.current_question is not None
        correct_answer = self.current_question.answer
        if user_answer.lower() == correct_answer.lower():
            self.score += 1
            return True
        else:
            return False
