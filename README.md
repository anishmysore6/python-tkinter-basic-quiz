# CMSC 254 Quiz Program --- README

## ⚠️ IMPORTANT: This program was designed to run in **Thonny, NOT PyCharm!**

## 1. What This Program Does


This Python program creates a quiz using **Tkinter**, Python's built-in
library for creating graphical windows.

The quiz: - Displays 10 questions in a window. - Gives the user a text
box for each answer. - Checks answers when the user clicks **Submit
Quiz**. - Turns an answer box green when the answer is correct. - Turns
an answer box pink when the answer is incorrect. - Displays the user's
final score out of 10.

Although the current questions are about CMSC 254 and Python, you can
customize the quiz for another class, subject, or topic.

## 2. Requirements

-   Python 3
-   Tkinter (included with most standard Python installations)

No additional packages are required.

## 3. How to Run the Program

1.  Open the project in PyCharm or another Python IDE.
2.  Open the quiz `.py` file.
3.  Run the file.
4.  Type an answer in each box.
5.  Click **Submit Quiz** to see your results.

## 4. The Most Important Part: Changing the Questions and Answers

Near the top of the Python file, you will find two lists:

``` python
# Questions bank
questions = [
    "What symbol is used to assign a value to a variable in Python?",
    "What function is used to get information from the user in Python?",
    "What operator gives the remainder after division in Python?",
    # Add or change questions here
]

# Answer bank
answers = [
    "=",
    "input()",
    "%",
    # Add or change answers here
]
```

These two lists work together:

-   `questions` contains the questions displayed to the user.
-   `answers` contains the correct answers.
-   The answer at a particular position must correspond to the question
    at that same position.

For example:

``` python
questions = [
    "What is the capital of France?",
    "What is 5 + 5?",
    "What programming language are we using?"
]

answers = [
    "Paris",
    "10",
    "Python"
]
```

The first question is checked against the first answer, the second
against the second, and so on.

**Important:** Keep the questions and answers in the same order. If you
move a question, move its matching answer too.

You can change the wording and subject of the questions without changing
the basic quiz logic.

## 5. How to Accept More Than One Correct Answer

The original program accepts only one answer for each question. For
example, if the correct answer is `"Python"`, typing `"python"` works
because the program converts the response to lowercase, but typing
`"Py"` does not.

If you want a question to accept multiple answers, change that
question's answer from a string into a list.

### Original version

``` python
answers = [
    "Paris",
    "10",
    "Python"
]
```

### Modified version

``` python
answers = [
    ["Paris", "paris, france"],
    ["10", "ten"],
    ["Python", "python 3"]
]
```

Now update the answer-checking condition inside `check_answers()`.

Find this line:

``` python
if user_answers[n] == answers[n]:
```

Replace it with:

``` python
if user_answers[n] in answers[n]:
```

This works because each answer is now a list of acceptable responses.

**Note:** When using this modified version, make every answer in the
`answers` list a list, even if a question has only one acceptable
answer.

For example:

``` python
answers = [
    ["Paris"],
    ["10", "ten"],
    ["Python", "python 3"]
]
```

This lets you decide exactly which responses should count as correct.

## 6. How Answer Checking Works

Inside the `check_answers()` function, the program reads what the user
typed:

``` python
answer1 = entry1.get().strip().lower()
```

The three important parts are:

-   `.get()` retrieves the text from the answer box.
-   `.strip()` removes extra spaces at the beginning and end.
-   `.lower()` converts the response to lowercase.

For example, these responses are treated the same:

-   `Python`
-   `python`
-   `PYTHON`

The program then puts all user responses into a list:

``` python
user_answers = [
    answer1, answer2, answer3, answer4, answer5,
    answer6, answer7, answer8, answer9, answer10
]
```

It compares each response with the matching correct answer.

If the response is correct: - The answer box turns green. - The score
increases by 1.

If the response is incorrect: - The answer box turns pink.

## 7. How to Change the Number of Questions

The current program is designed for exactly 10 questions. The number 10
appears in several places, so changing only the question and answer
lists is not enough.

If you want to add or remove questions, you must update these parts:

### A. Questions and answers

Add or remove matching items in both lists.

### B. Answer boxes

The current program creates 10 separate answer boxes:

``` python
entry1 = tk.Entry(question_frame)
entry2 = tk.Entry(question_frame)
# ...
entry10 = tk.Entry(question_frame)
```

You must create or remove the corresponding answer boxes.

### C. Question labels

The program also displays each question using separate labels:

``` python
tk.Label(question_frame, text=questions[0], ...)
```

Each question needs a corresponding label and entry box.

### D. Answer-checking function

Update the `user_answers` and `entries` lists so they contain all the
answer boxes.

### E. The checking loop

Find:

``` python
while n < 10:
```

Change `10` to the number of questions.

### F. Final score

Find:

``` python
result_label.config(text=f'Your score is {gui_score} out of 10')
```

Change the `10` to the new number of questions.

**Tip:** The current program uses separate variables (`entry1`,
`entry2`, etc.). That makes changing the number of questions more
complicated. A future improvement would be to use a loop to
automatically create the question labels and answer boxes based on the
length of the `questions` list.

## 8. How to Change the Quiz Title and Appearance

You can customize the title and appearance without changing the quiz's
answer-checking logic.

### Change the window title

Find:

``` python
root.title("Python & CMSC 254 Quiz")
```

Replace the text with your desired title:

``` python
root.title("Biology Review Quiz")
```

### Change the introduction

Find:

``` python
intro_text = "Welcome to our quiz!\nFill in each blank, then click Submit Quiz to see your score."
```

Replace the message with your own introduction.

### Change colors

Some examples:

``` python
root.configure(bg="lightgray")
```

Changes the window background.

``` python
entries[n].config(bg="lightgreen")
```

Changes a correct answer box to green.

``` python
entries[n].config(bg="pink")
```

Changes an incorrect answer box to pink.

You can replace these color names with other Tkinter-supported color
names.

## 9. Important Variables and Functions

  -----------------------------------------------------------------------
  Variable or function                Purpose
  ----------------------------------- -----------------------------------
  `questions`                         Stores the quiz questions.

  `answers`                           Stores the correct answers.

  `score`                             Stores the score used by the
                                      console quiz section.

  `i`                                 Tracks the question number in the
                                      console quiz section.

  `check_answers()`                   Checks the answers entered in the
                                      graphical quiz.

  `user_answers`                      Stores the user's responses.

  `entries`                           Stores the Tkinter answer boxes.

  `gui_score`                         Tracks the graphical quiz score.

  `result_label`                      Displays the final score.

  `root.mainloop()`                   Keeps the quiz window running.
  -----------------------------------------------------------------------

## 10. A Few Things to Remember

1.  **Keep the lists matched:** Every question needs a corresponding
    answer.
2.  **Keep the order consistent:** Question 1 must match answer 1,
    question 2 must match answer 2, and so on.
3.  **Multiple answers require a code change:** Simply adding another
    answer to the original string-based answer list will not work.
4.  **The current GUI has 10 fixed question positions:** Adding or
    removing questions requires updating the GUI and scoring logic too.
5.  **Capitalization and extra spaces:** The existing `.strip().lower()`
    code makes answer checking less sensitive to capitalization and
    surrounding spaces.
6.  **The console quiz is separate:** The earlier console-based quiz is
    inside a triple-quoted block, so it is not currently executed. The
    active quiz is the Tkinter version.

## 11. Quick Customization Example

Suppose you want to turn the current quiz into a geography quiz.

You can replace the two lists with:

``` python
questions = [
    "What is the capital of Japan?",
    "Which continent is Brazil located in?",
    "What is the largest ocean?",
    "What is the capital of Italy?",
    "Which country is famous for the Great Pyramids?"
]

answers = [
    "Tokyo",
    "South America",
    "Pacific Ocean",
    "Rome",
    "Egypt"
]
```

If you use five questions instead of ten, remember that the current GUI
still expects 10 questions. You must also update the GUI and checking
logic as explained in Section 7.

------------------------------------------------------------------------

**In short:** To change what the quiz asks, edit the `questions` list.
To change what the quiz accepts as correct, edit the matching `answers`
list. To accept multiple valid responses, use lists of acceptable
answers and change the comparison inside `check_answers()`.
