score = 0
i = 0
# Questions bank
questions = [
    "What symbol is used to assign a value to a variable in Python?",
    "What function is used to get information from the user in Python?",
    "What operator gives the remainder after division in Python?",
    "What operator means less than or equal to in Python?",
    "Which loop is commonly used to repeat code while a condition is true?",
     "food = [pizza, burger, sandwich, pasta] is an example of a what?",
    "What keyword is used to create a function in Python?",
    "How many lecture hours per week does CMSC 254 have?",
    "How many credits is CMSC 254?",
    "What percentage of the CMSC 254 grade comes from Homework/Readings?"
]
# Answer bank
answers = [
    "=",
    "input()",
    "%",
    "<=",
    "while",
    "list",
    "def",
    "3",
    "4",
    "25"
]

'''
# Welcome text
print("Welcome to the CMSC 254 Introduction to Problem Solving Quiz!")
print()
# 'i' tells the quiz the number of the question, ends at question 10
while i < 10:
    # The user has to enter an answer when the program asks the question. 
    answer = input(questions[i] + " ")
    # The users response is defined by the variable 'answer.'
    # If 'answer' has the same value as the value inside the answer list, the program will say it is correct
    if answer == answers[i]:
        print("That's correct!")
        # score goes up by 1 for a correct question
        score += 1
    else:
        # if the answer the user provides doesn't match what is inside the answers list, the program will say it is incorrect
        print("That's incorrect.")
        print("The correct answer is:", answers[i])
    # program moves to the next question after each response from the user
    print()
    i += 1
# program gives the final score at the end by calling back 'score'
print("Your final score is:")
print(score)
print("out of 10")
'''


#-----tkinter------
# tkinter is Python's built-in library for making windows, labels, text boxes and buttons.
# "as tk" is a nickname, so we can type tk.Label instead of tkinter.Label.
import tkinter as tk


# This function runs when the user clicks the "Submit Quiz" button.
# It reads every answer box, checks the answers, colors the boxes and shows the score.
def check_answers():
    # .get() reads the text the user typed into an answer box.
    # .strip() removes extra spaces and .lower() makes capital letters lowercase,
    # so "While" and " while " both count as "while".
    answer1 = entry1.get().strip().lower()
    answer2 = entry2.get().strip().lower()
    answer3 = entry3.get().strip().lower()
    answer4 = entry4.get().strip().lower()
    answer5 = entry5.get().strip().lower()
    answer6 = entry6.get().strip().lower()
    answer7 = entry7.get().strip().lower()
    answer8 = entry8.get().strip().lower()
    answer9 = entry9.get().strip().lower()
    answer10 = entry10.get().strip().lower()
    # Put the user's answers in a list so they line up with the 'answers' list
    # (user_answers[0] is compared to answers[0], user_answers[1] to answers[1], and so on).
    user_answers = [answer1, answer2, answer3, answer4, answer5,
                    answer6, answer7, answer8, answer9, answer10]
    # Put the answer boxes in a list too, so the loop can change each box's color.
    entries = [entry1, entry2, entry3, entry4, entry5,
               entry6, entry7, entry8, entry9, entry10]
    # The score starts at 0 and goes up by 1 for every correct answer.
    gui_score = 0
    # n is the question number (0 to 9), like 'i' in the console quiz.
    n = 0
    while n < 10:
        # If the user's answer matches the correct answer...
        if user_answers[n] == answers[n]:
            # .config() changes a widget after it's made. bg = background color.
            # The box turns green and the score goes up by 1.
            entries[n].config(bg="lightgreen")
            gui_score += 1
        else:
            # Wrong answer: the box turns pink.
            entries[n].config(bg="pink")
        # Move on to the next question.
        n += 1
    # Change the text of the result label at the bottom to show the score.
    # The f before the quotes makes it an f-string, so {gui_score} is replaced by the number.
    result_label.config(text=f'Your score is {gui_score} out of 10')


# tk.Tk() creates the main window. We call it 'root'. Everything else goes inside it.
root = tk.Tk()
# .title() sets the text in the window's top bar.
root.title("Python & CMSC 254 Quiz")
# .configure(bg=...) sets the background color of the window.
root.configure(bg="lightgray")

# Introduction title
# \n starts a new line inside the text.
intro_text = "Welcome to our quiz!\nFill in each blank, then click Submit Quiz to see your score."
# A Label shows text. fg = text color, bg = background color, font = (font name, size).
intro_label = tk.Label(text=intro_text, bg="blue", fg="white", font=("Arial", 14))
# .pack() places the label in the window, stacking it from the top down.
# pady = empty space above and below it, padx = empty space on its left and right.
intro_label.pack(pady=10, padx=5)

# A Frame is an invisible box that holds other widgets together.
# All the questions and answer boxes go inside question_frame.
question_frame = tk.Frame(root, bg="lightgray")
question_frame.pack(pady=10, padx=10)

# Every question has 2 parts:
#   1. A Label that shows the question text, taken from the 'questions' list.
#   2. An Entry, which is a one-line text box where the user types the answer.
# .grid(row=..., column=...) places each one in rows and columns, like a table.
# wraplength=350 moves long questions onto a new line after 350 pixels.

# Questions 1-5 (left column, column=0)
tk.Label(question_frame, text=questions[0], fg="blue", bg="lightgray", wraplength=350).grid(row=0, column=0, padx=5, pady=5)
entry1 = tk.Entry(question_frame)
entry1.grid(row=1, column=0, padx=5, pady=5)
tk.Label(question_frame, text=questions[1], fg="blue", bg="lightgray", wraplength=350).grid(row=2, column=0, padx=5, pady=5)
entry2 = tk.Entry(question_frame)
entry2.grid(row=3, column=0, padx=5, pady=5)
tk.Label(question_frame, text=questions[2], fg="blue", bg="lightgray", wraplength=350).grid(row=4, column=0, padx=5, pady=5)
entry3 = tk.Entry(question_frame)
entry3.grid(row=5, column=0, padx=5, pady=5)
tk.Label(question_frame, text=questions[3], fg="blue", bg="lightgray", wraplength=350).grid(row=6, column=0, padx=5, pady=5)
entry4 = tk.Entry(question_frame)
entry4.grid(row=7, column=0, padx=5, pady=5)
tk.Label(question_frame, text=questions[4], fg="blue", bg="lightgray", wraplength=350).grid(row=8, column=0, padx=5, pady=5)
entry5 = tk.Entry(question_frame)
entry5.grid(row=9, column=0, padx=5, pady=5)

# Questions 6-10 (right column, column=1)
tk.Label(question_frame, text=questions[5], fg="blue", bg="lightgray", wraplength=350).grid(row=0, column=1, padx=5, pady=5)
entry6 = tk.Entry(question_frame)
entry6.grid(row=1, column=1, padx=5, pady=5)
tk.Label(question_frame, text=questions[6], fg="blue", bg="lightgray", wraplength=350).grid(row=2, column=1, padx=5, pady=5)
entry7 = tk.Entry(question_frame)
entry7.grid(row=3, column=1, padx=5, pady=5)
tk.Label(question_frame, text=questions[7], fg="blue", bg="lightgray", wraplength=350).grid(row=4, column=1, padx=5, pady=5)
entry8 = tk.Entry(question_frame)
entry8.grid(row=5, column=1, padx=5, pady=5)
tk.Label(question_frame, text=questions[8], fg="blue", bg="lightgray", wraplength=350).grid(row=6, column=1, padx=5, pady=5)
entry9 = tk.Entry(question_frame)
entry9.grid(row=7, column=1, padx=5, pady=5)
tk.Label(question_frame, text=questions[9], fg="blue", bg="lightgray", wraplength=350).grid(row=8, column=1, padx=5, pady=5)
entry10 = tk.Entry(question_frame)
entry10.grid(row=9, column=1, padx=5, pady=5)

# A Button runs a function when it's clicked.
# command=check_answers tells it which function to run.
# There are no () after check_answers because we're giving the button the function,
# not running it right now.
submit_button = tk.Button(text='Submit Quiz', command=check_answers)
submit_button.pack(pady=10)

# This label shows the score. It starts with "-" until the quiz is submitted,
# then check_answers changes its text with .config().
result_label = tk.Label(text='Your score is - out of 10', bg="blue", fg="white", font=("Arial", 14))
result_label.pack(pady=10)

# mainloop() keeps the window open and waits for the user to type and click.
# Without it, the window would close right away.
root.mainloop()
