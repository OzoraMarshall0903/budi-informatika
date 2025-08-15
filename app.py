
from flask import Flask, render_template, request, jsonify
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Check for API key
api_key = os.getenv("GEMINI_API_KEY")
if not api_key or api_key == "MASUKKAN_API_KEY_ANDA_DISINI":
    print("ERROR: GEMINI_API_KEY not found or not set in .env file.")
    print("Please create a .env file in the root directory and add your API key as GEMINI_API_KEY=your_api_key")
    exit()

# Import your existing modules
from quiz import get_random_question
from chatbox import chat_with_ai

app = Flask(__name__)

# It's important to set the secret key for session management
app.secret_key = os.urandom(24)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/question/<topic>')
def get_question(topic):
    question = get_random_question(topic)
    return jsonify(question)

@app.route('/api/chat', methods=['POST'])
def chat():
    user_input = request.json.get('message')
    response = chat_with_ai(user_input)
    return jsonify({'response': response})

if __name__ == '__main__':
    app.run(host='0.0.0.0', debug=True)
