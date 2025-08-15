def display_home_screen():
    print("Selamat datang di aplikasi kalkulus!")
    print("1. Limit")
    print("2. Integral")
    print("3. Diferensial")
    print("4. Chatbox AI")
    print("5. Keluar")

def display_question(question_data):
    print(question_data["question"])
    for idx, option in enumerate(question_data["options"], start=1):
        print(f"{idx}. {option}")

def get_user_answer():
    answer = input("Pilih jawaban (1-4): ")
    return answer
