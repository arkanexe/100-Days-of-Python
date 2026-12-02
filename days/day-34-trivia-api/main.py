from data import question_data
from question_model import Question
from quiz_brain import QuizBrain
from ui import QuizInterface

# TODO (Milestone 3): Import QuizInterface from ui

question_bank = []
for question in question_data:
    question_text = question["question"]
    question_answer = question["correct_answer"]
    new_question = Question(question_text, question_answer)
    question_bank.append(new_question)

quiz = QuizBrain(question_bank)
quiz_ui = QuizInterface(quiz)

# TODO (Milestone 3): Replace the console `while` loop below with `quiz_ui = QuizInterface(quiz)`
# while quiz.still_has_questions():
#     quiz.next_question()


print("You've completed the quiz")
print(f"Your final score was: {quiz.score}/{quiz.question_number}")
