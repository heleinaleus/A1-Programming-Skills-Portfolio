from tkinter import *
import random

quiz=Tk()
quiz.title("Maths Quiz")
quiz.geometry("350x235")
quiz.config(bg='#9dc5eb')
quiz.resizable(0,0)

def display_menu():
    #removes all the widgets from the window
    for widget in quiz.winfo_children():
        widget.destroy()
        #shows the difficulty level menu at the start 
    Label(quiz, text="DIFFICULTY LEVEL", font=('Arial', 16), bg='#9dc5eb').pack(pady=20)
    Button(quiz, text="1. Easy", command=lambda: start_quiz(1)).pack(pady=5)
    Button(quiz, text="2. Moderate", command=lambda: start_quiz(2)).pack(pady=5)
    Button(quiz, text="3. Advanced", command=lambda: start_quiz(3)).pack(pady=5)

def start_quiz(level):
    #sets the difficulty level and resets quiz
    global difficulty, score, questions
    difficulty=level
    score=0
    questions=0
    next_question()

def next_question():
    #next math problem
    global attempts, num1, num2, operation, correct_answer
    if questions >= 10:
        display_results()
        return
    attempts=0
    num1, num2=random_int(difficulty)
    operation=decide_operation()
    if operation == '-':
        if num1 < num2:
            num1, num2 = num2, num1
    correct_answer=num1 + num2 if operation == '+' else num1 - num2
    display_problem()

def random_int(level):
    #generates random numbers based on the difficulty level the user chose 
    if level == 1: 
        num_range= [1,2,3,4,5,6,7,8,9]
        return random.choice(num_range), random.choice(num_range)
    elif level == 2: 
        return random.randint(10, 99), random.randint(10, 99)
    else:
        return random.randint(1000, 9999), random.randint(1000, 9999)

def decide_operation():
    #randomly chooses + or - 
    return random.choice(['+', '-'])

def display_problem():
    #shows the question and accepts user answer
    for widget in quiz.winfo_children():
        widget.destroy()
    global entry, feedback_label
    #problem display
    Label(quiz, text=f"{num1} {operation} {num2} =", font=('Arial', 14), bg='#9dc5eb').place(relx=0.2, rely=0.1, relwidth=0.6, relheight=0.2)
    
    feedback_label=Label(quiz, text="", fg="black", font=("Arial", 12), bg='#9dc5eb')
    feedback_label.place(relx=0.2, rely=0.25, relwidth=0.6, relheight=0.13)
    
    entry=Entry(quiz, font=('Arial', 12), width=10, justify='center', bg='white')
    entry.place(relx=0.35, rely=0.4, relwidth=0.3, relheight=0.1)
    entry.focus()
    entry.bind('<Return>', lambda e: check_answer())
    
    Button(quiz, text="Submit", command=check_answer, font=('Arial', 10)).place(relx=0.35, rely=0.55, relwidth=0.3, relheight=0.1)
    Label(quiz, text=f"Score: {score} / {questions * 10}", font=('Arial', 12), bg='#9dc5eb').place(relx=0.3, rely=0.7, relwidth=0.4, relheight=0.1)
    Label(quiz, text=f"Q {questions + 1}/10", font=('Arial', 10), bg='#9dc5eb').place(relx=0.4, rely=0.8, relwidth=0.2, relheight=0.05)

def is_correct(user_answer, correct_answer, attempts):
    #checks if the user answer is correct and returns the result
    if user_answer == correct_answer:
        points= 10 if attempts == 1 else 5
        return True, points, f"Correct! +{points} points"
    elif attempts == 1:
        return False, 0, "Wrong! Try again."
    else:
        return False, 0, f"Wrong! Answer: {correct_answer}"

def check_answer():
    #validates and processes the user answer
    global attempts, score, questions
    if not entry.get().strip():
        feedback_label.config(text="Enter a number!", fg="red", bg="#9dc5eb")
                              
        return
    try:
        user_answer=int(entry.get())
    except ValueError:
        feedback_label.config(text="Enter a valid number!", fg="red", bg='#9dc5eb')
        entry.delete(0, END)
        entry.focus()
        return
    attempts += 1
    is_correct_flag, points, message=is_correct(user_answer, correct_answer, attempts)
    feedback_label.config(text=message, fg="green" if is_correct_flag else "red" if attempts > 1 else "orange", bg='#9dc5eb')
    if is_correct_flag:
        score += points
        questions += 1
        entry.delete(0, END)
        quiz.after(1500, next_question)
    elif attempts == 1:
        entry.delete(0, END)
        entry.focus()
    else:
        questions += 1
        entry.delete(0, END)
        quiz.after(1500, next_question)

def display_results():
    #shows the final score of the user 
    for widget in quiz.winfo_children():
        widget.destroy()
    total=100
    rank="A+" if score >= 90 else "A" if score >= 80 else "B" if score >= 70 else "C" if score >= 60 else "D"
    Label(quiz, text="Quiz Complete!", font=('Arial', 16), bg='#9dc5eb').pack(pady=20)
    Label(quiz, text=f"Score: {score} / {total}", font=('Arial', 14), bg='#9dc5eb').pack(pady=10)
    Label(quiz, text=f"Rank: {rank}", font=('Arial', 14), bg='#9dc5eb').pack(pady=10)
    Button(quiz, text="Play Again", command=display_menu, font=('Arial', 12)).pack(pady=10)

display_menu()
quiz.mainloop()
