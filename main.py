# Import necessary libraries
import random
import sys
import os

# Add the current directory to the path to import modules
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Import required modules
from quiz import get_random_question
from chatbox import start_chat, generate_question_with_gemini

# Function to display the home screen
def display_home_screen():
    print("\n" + "="*50)
    print("SELAMAT DATANG DI APLIKASI KALKULUS!")
    print("="*50)
    print("1. Latihan Soal Limit")
    print("2. Latihan Soal Integral")
    print("3. Latihan Soal Diferensial")
    print("4. Chatbox AI dengan Gemini 2.5 Flash")
    print("5. Keluar")
    print("="*50)

# Function to display a question
def display_question(question):
    print("\n" + "-"*50)
    print(f"Soal: {question['question']}")
    print("Pilihan jawaban:")
    for i, option in enumerate(question['options'], 1):
        print(f"{i}. {option}")
    print("-"*50)

# Function to get user's answer
def get_user_answer():
    while True:
        try:
            answer = input("\nPilih jawaban (1-4): ")
            if answer in ['1', '2', '3', '4']:
                return int(answer)
            else:
                print("Masukkan angka 1-4!")
        except ValueError:
            print("Masukkan angka yang valid!")

# Function to check answer
def check_answer(question, user_choice):
    selected_option = question["options"][user_choice - 1]
    if selected_option == question["answer"]:
        print("✅ Jawaban Anda benar!")
        return True
    else:
        print(f"❌ Jawaban Anda salah. Jawaban yang benar: {question['answer']}")
        return False

# Function to handle quiz for a specific topic
def handle_quiz(topic_name, topic_display):
    print(f"\n🎯 Mode Latihan: {topic_display}")
    question = get_random_question(topic_name)
    if question:
        display_question(question)
        answer = get_user_answer()
        check_answer(question, answer)
    else:
        print("Maaf, soal untuk topik ini belum tersedia.")

# Main function to run the application
def main():
    print("🚀 Memuat aplikasi kalkulus...")
    
    while True:
        display_home_screen()
        choice = input("\nPilih opsi (1-5): ").strip()
        
        if choice == '1':
            handle_quiz("limit", "Limit")
        
        elif choice == '2':
            handle_quiz("integral", "Integral")
        
        elif choice == '3':
            handle_quiz("differential", "Diferensial")
        
        elif choice == '4':
            start_chat()
        
        elif choice == '5':
            print("\n👋 Terima kasih telah menggunakan aplikasi ini!")
            print("Semoga sukses dalam belajar kalkulus!")
            break
        
        else:
            print("⚠️ Pilihan tidak valid. Silakan pilih 1-5.")

if __name__ == "__main__":
    main()
