from tkinter import *
from tkinter import ttk
from tkinter import messagebox

def load_students():
    students = []
    try:
        with open("studentMarks.txt", "r") as file_handler:
            lines= file_handler.readlines()
            num_students= int(lines[0].strip())  #reads the first line of the number of students
            for line in lines[1:num_students+1]:
                data= line.strip().split(",")
                if len(data) == 6:
                    code= int(data[0])
                    name=data[1]
                    coursework_total= int(data[2]) + int(data[3]) + int(data[4])
                    exam_mark=int(data[5])
                    students.append({
                        "code": code,
                        "name": name,
                        "coursework": coursework_total,
                        "exam": exam_mark
                    })
                    
    except FileNotFoundError:
        messagebox.showerror("Error", "studentMarks.txt file not found.")
    return students

def calculate_grade(percentage):
    #calculates the grade from percentage
    if percentage >= 70:
        return "A"
    elif percentage >= 60:
        return "B"
    elif percentage >= 50:
        return "C"
    elif percentage >= 40:
        return "D"
    else:
        return "F"

def view_all_records():
    #shows all the student records
    txtarea.config(state='normal')
    txtarea.delete(1.0, END)
    total_percentage=0

    for s in students:
        overall=((s["coursework"] + s["exam"]) / 160) * 100
        grade=calculate_grade(overall)
        total_percentage += overall

        txtarea.insert(END, f"Name: {s['name']}\n")
        txtarea.insert(END, f"Number: {s['code']}\n")
        txtarea.insert(END, f"Coursework Total: {s['coursework']}\n")
        txtarea.insert(END, f"Exam Mark: {s['exam']}\n")
        txtarea.insert(END, f"Overall Percentage: {overall:.2f}%\n")
        txtarea.insert(END, f"Grade: {grade}\n\n")

    average=total_percentage / len(students)
    txtarea.insert(END, f"Number of Students: {len(students)}\n")
    txtarea.insert(END, f"Average Percentage: {average:.2f}%\n")
    txtarea.config(state='disabled')

def view_individual_record():
    #shows one of the student's record
    selected_name=student_dropdown.get()
    if not selected_name:
       messagebox.showwarning("Warning", "Please select a student.")
       return

    for s in students:
        if s["name"] == selected_name:
            txtarea.config(state='normal')
            txtarea.delete(1.0, END)
            overall= ((s["coursework"] + s["exam"]) / 160) * 100
            grade = calculate_grade(overall)
            txtarea.insert(END, f"Name: {s['name']}\n")
            txtarea.insert(END, f"Number: {s['code']}\n")
            txtarea.insert(END, f"Coursework Total: {s['coursework']}\n")
            txtarea.insert(END, f"Exam Mark: {s['exam']}\n")
            txtarea.insert(END, f"Overall Percentage: {overall:.2f}%\n")
            txtarea.insert(END, f"Grade: {grade}\n")
            txtarea.config(state='disabled')
            break

def show_highest_score():
    #shows the highest scorer
    highest=max(students, key=lambda s: (s["coursework"] + s["exam"]))
    txtarea.config(state='normal')
    txtarea.delete(1.0, END)
    overall= ((highest["coursework"] + highest["exam"]) / 160) * 100
    grade = calculate_grade(overall)
    txtarea.insert(END, f"Highest Scorer:\n\n")
    txtarea.insert(END, f"Name: {highest['name']}\nNumber: {highest['code']}\n")
    txtarea.insert(END, f"Coursework Total: {highest['coursework']}\nExam Mark: {highest['exam']}\n")
    txtarea.insert(END, f"Overall Percentage: {overall:.2f}%\nGrade: {grade}")
    txtarea.config(state='disabled')

def show_lowest_score():
    #shows the lowest scorer
    lowest=min(students, key=lambda s: (s["coursework"] +s["exam"]))
    txtarea.config(state='normal')
    txtarea.delete(1.0, END)
    overall= ((lowest["coursework"] + lowest["exam"]) / 160)*100
    grade=calculate_grade(overall)
    txtarea.insert(END, f"Lowest Scorer:\n\n")
    txtarea.insert(END, f"Name: {lowest['name']}\nNumber: {lowest['code']}\n")
    txtarea.insert(END, f"Coursework Total: {lowest['coursework']}\nExam Mark: {lowest['exam']}\n")
    txtarea.insert(END, f"Overall Percentage: {overall:.2f}%\nGrade: {grade}")
    txtarea.config(state='disabled')

root=Tk()
root.title("Student Manager")
root.geometry("640x450")
root.config(bg="#f0f4f7")
root.resizable(0,0)

title_label=Label(root, text="Student Manager",relief=SOLID, bg="#f0f4f7", fg="black", font=('Roboto',15,'bold')).pack(pady=10)

button1=Button(root, text="View All Student Records", command=view_all_records).place(x=50, y=60, width=150, height=30)
button2=Button(root, text="Show Highest Score", command=show_highest_score).place(x=220, y=60, width=150, height=30)
button3=Button(root, text="Show Lowest Score", command=show_lowest_score).place(x=390, y=60, width=150, height=30)

label_individual=Label(root, text="View Individual Student Record:", bg="#f0f4f7", font=('Arial',10)).place(x=40, y=120)

students=load_students()
student_names=[s["name"] for s in students]

student_dropdown=ttk.Combobox(root, values=student_names, state='readonly')
student_dropdown.place(x=260, y=120, width=150)

button_view=Button(root, text="View Record", command=view_individual_record)
button_view.place(x=430, y=118, width=100, height=25)

txtarea=Text(root, width=70, height=15, wrap=WORD)
txtarea.place(x=40, y=170)
txtarea.config(state='disabled')

root.mainloop()
