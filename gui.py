import tkinter as tk
from tkinter import messagebox, PhotoImage
from quiz import get_random_question
from chatbox import start_chat, generate_question_with_gemini

class CalculatorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Aplikasi Kalkulus")
        self.root.geometry("1920x1080")  # Set to full screen
        self.background_image = PhotoImage(file="Untitled design (1).png")  # Update with actual path
        self.background_label = tk.Label(self.root, image=self.background_image)
        self.background_label.place(relwidth=1, relheight=1)
        self.root.configure(bg="#f9e79f")

        self.create_home_screen()

    def create_home_screen(self):
        title = tk.Label(self.root, text="SELAMAT DATANG DI APLIKASI KALKULUS!", font=("Arial", 24), bg="#f9e79f")
        title.pack(pady=20)

        options = [
            ("Latihan Soal Limit", self.start_quiz_limit),
            ("Latihan Soal Integral", self.start_quiz_integral),
            ("Latihan Soal Diferensial", self.start_quiz_differential),
            ("Chatbox AI dengan Gemini 2.5 Flash", self.start_chat),
            ("Generate Soal Baru dengan AI", self.generate_question),
            ("Keluar", self.exit_app)
        ]

        for text, command in options:
            button = tk.Button(self.root, text=text, command=command, font=("Arial", 16), bg="#a3d9a5", width=30)
            button.pack(pady=10)

    def start_quiz_limit(self):
        self.handle_quiz("limit", "Limit")

    def start_quiz_integral(self):
        self.handle_quiz("integral", "Integral")

    def start_quiz_differential(self):
        self.handle_quiz("differential", "Diferensial")

    def start_chat(self):
        start_chat()

    def generate_question(self):
        topic = "limit"  # Example topic
        generate_question_with_gemini(topic)

    def exit_app(self):
        self.root.quit()

    def handle_quiz(self, topic_name, topic_display):
        question = get_random_question(topic_name)
        if question:
            self.display_question(question)
        else:
            messagebox.showinfo("Info", "Soal untuk topik ini belum tersedia.")

    def display_question(self, question):
        for widget in self.root.winfo_children():
            widget.destroy()
        self.create_home_screen()  # Recreate home screen for consistency

        question_label = tk.Label(self.root, text=question['question'], font=("Arial", 16))
        question_label.pack(pady=10)

        for i, option in enumerate(question['options'], 1):
            button = tk.Button(self.root, text=option, command=lambda choice=i: self.check_answer(question, choice))
            button.pack(pady=5)

    def check_answer(self, question, user_choice):
        selected_option = question["options"][user_choice - 1]
        if selected_option == question["answer"]:
            messagebox.showinfo("Result", "✅ Jawaban Anda benar!")
        else:
            messagebox.showinfo("Result", f"❌ Jawaban Anda salah. Jawaban yang benar: {question['answer']}")

if __name__ == "__main__":
    root = tk.Tk()
    app = CalculatorApp(root)
    root.mainloop()
