import google.generativeai as genai
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Configure Gemini API
api_key = os.getenv("GEMINI_API_KEY")
genai.configure(api_key=api_key)

# Initialize Gemini 2.5 Flash model
model = genai.GenerativeModel('gemini-2.5-flash')

def chat_with_ai(user_input):
    """Chat with Gemini 2.5 Flash model"""
    try:
        response = model.generate_content(user_input)
        return response.text
    except Exception as e:
        return f"Maaf, terjadi kesalahan: {str(e)}"

def generate_question_with_gemini(topic):
    """Generate calculus questions using Gemini 2.5 Flash"""
    try:
        prompt = f"""
        Buatlah 1 soal kalkulus tentang {topic} dengan tingkat kesulitan menengah.
        Format jawaban:
        Soal: [pertanyaan]
        Pilihan:
        A. [opsi 1]
        B. [opsi 2]
        C. [opsi 3]
        D. [opsi 4]
        Jawaban: [jawaban yang benar]
        Penjelasan: [penjelasan singkat]
        """
        
        response = model.generate_content(prompt)
        print("\n" + "="*60)
        print("📚 SOAL BARU DARI AI:")
        print("="*60)
        print(response.text)
        print("="*60)
        
    except Exception as e:
        print(f"❌ Gagal generate soal: {str(e)}")

def start_chat():
    """Interactive chat with Gemini 2.5 Flash"""
    print("\n" + "="*60)
    print("🤖 CHATBOX AI - GEMINI 2.5 FLASH")
    print("="*60)
    print("Ketik 'keluar' untuk mengakhiri")
    print("Contoh pertanyaan: 'Jelaskan limit fungsi' atau 'Bagaimana cara menghitung integral?'")
    print("-"*60)
    
    while True:
        user_input = input("\nAnda: ").strip()
        if user_input.lower() == 'keluar':
            print("👋 Chatbox ditutup.")
            break
        if user_input:
            response = chat_with_ai(user_input)
            print(f"\nAI: {response}")
        else:
            print("Silakan masukkan pertanyaan!")
