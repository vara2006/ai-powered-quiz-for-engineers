import tkinter as tk
from tkinter import messagebox
import random

score = 0
question_index = 0
TOTAL_QUESTIONS = 5
level = 1
questions = []

# -------- QUESTION GENERATOR -------- #

def generate_question(current_level):

    # LEVEL 1 - BASIC
    if current_level == 1:
        data = {
            "Java": {
                "JVM": "Java Virtual Machine",
                "OOP": "Object Oriented Programming"
            },
            "Python": {
                "Indentation": "Defines code blocks",
                "Interpreter": "Executes code line by line"
            },
            "DBMS": {
                "Primary Key": "Unique identifier",
                "SQL": "Query language"
            },
            "Quantum": {
                "Qubit": "Quantum bit",
                "Superposition": "0 and 1 simultaneously"
            }
        }

    # LEVEL 2 - INTERMEDIATE
    elif current_level == 2:
        data = {
            "Java": {
                "Inheritance": "Acquire properties of another class",
                "Encapsulation": "Binding data and methods"
            },
            "Python": {
                "Decorator": "Modifies function behavior",
                "Generator": "Produces values lazily"
            },
            "DBMS": {
                "Normalization": "Removes redundancy",
                "Foreign Key": "Links two tables"
            },
            "Quantum": {
                "Entanglement": "Quantum correlation",
                "Quantum Gate": "Operation on qubits"
            }
        }

    # LEVEL 3 - ADVANCED
    else:
        data = {
            "Java": {
                "Polymorphism": "Many forms of methods",
                "Abstraction": "Hiding implementation details"
            },
            "Python": {
                "Metaclass": "Class of a class",
                "GIL": "Global Interpreter Lock"
            },
            "DBMS": {
                "ACID": "Transaction properties",
                "Indexing": "Improves query performance"
            },
            "Quantum": {
                "Quantum Supremacy": "Quantum outperforms classical",
                "Quantum Algorithm": "Algorithm for quantum systems"
            }
        }

    topic = random.choice(list(data.keys()))
    concept = random.choice(list(data[topic].keys()))
    correct = data[topic][concept]

    wrong_options = [
        "Hardware component",
        "Operating system feature",
        "Network protocol"
    ]

    options = [correct] + random.sample(wrong_options, 3)
    random.shuffle(options)

    return {
        "question": f"(Level {current_level}) In {topic}, what is {concept}?",
        "options": options,
        "answer": correct
    }

# -------- CREATE QUESTIONS -------- #

def create_questions():
    global questions, question_index, score
    questions = [generate_question(level) for _ in range(TOTAL_QUESTIONS)]
    question_index = 0
    score = 0

# -------- LOAD QUESTION -------- #

def load_question():
    global question_index

    if question_index < TOTAL_QUESTIONS:
        q = questions[question_index]
        question_label.config(text=f"Q{question_index+1}. {q['question']}")

        for i in range(4):
            options[i].config(text=q["options"][i], value=q["options"][i])

        selected_option.set("")
    else:
        show_result()

# -------- SUBMIT -------- #

def submit_answer():
    global score, question_index

    selected = selected_option.get()

    if selected == "":
        messagebox.showwarning("Warning", "Select an answer!")
        return

    if selected == questions[question_index]["answer"]:
        score += 1

    question_index += 1
    load_question()

# -------- RESULT -------- #

def show_result():
    global level

    percentage = (score / TOTAL_QUESTIONS) * 100

    if percentage == 100:
        level += 1
        messagebox.showinfo(
            "Perfect Score!",
            f"🎉 100% Score!\nMoving to Level {level}"
        )
        create_questions()
        load_question()
    else:
        messagebox.showinfo(
            "Quiz Finished",
            f"Score: {score}/{TOTAL_QUESTIONS}\nPercentage: {percentage}%\n\nTry again to level up!"
        )
        root.quit()

# -------- GUI -------- #

root = tk.Tk()
root.title("Smart Dynamic Concept Quiz")
root.geometry("800x600")
root.configure(bg="white")

title = tk.Label(root,
                 text="Adaptive Programming + DBMS + Quantum Quiz",
                 font=("Arial", 16, "bold"),
                 bg="white")
title.pack(pady=15)

question_label = tk.Label(root,
                          text="",
                          font=("Arial", 13),
                          wraplength=750,
                          justify="left",
                          bg="white")
question_label.pack(pady=20)

selected_option = tk.StringVar()
options = []

for i in range(4):
    rb = tk.Radiobutton(root,
                        text="",
                        variable=selected_option,
                        font=("Arial", 12),
                        wraplength=700,
                        justify="left",
                        anchor="w",
                        bg="white",
                        value="")
    rb.pack(fill="x", padx=30, pady=5)
    options.append(rb)

submit_btn = tk.Button(root,
                       text="Submit",
                       font=("Arial", 14, "bold"),
                       bg="#4CAF50",
                       fg="white",
                       command=submit_answer)
submit_btn.pack(pady=25)

create_questions()
load_question()

root.mainloop()
