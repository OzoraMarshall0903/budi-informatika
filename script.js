
let currentQuestion = null;

function loadQuestion(topic) {
    fetch(`/api/question/${topic}`)
        .then(response => response.json())
        .then(data => {
            currentQuestion = data;
            const questionContainer = document.getElementById('question-container');
            let optionsHtml = '';
            data.options.forEach((option, index) => {
                optionsHtml += `<button onclick="checkAnswer(${index})">${option}</button>`;
            });
            questionContainer.innerHTML = `
                <p>${data.question}</p>
                <div id="options">
                    ${optionsHtml}
                </div>
                <div id="feedback"></div>
            `;
        });
}

function checkAnswer(selectedIndex) {
    const selectedOption = currentQuestion.options[selectedIndex];
    const feedback = document.getElementById('feedback');
    if (selectedOption === currentQuestion.answer) {
        feedback.innerHTML = '<p style="color: green;">Jawaban Anda benar!</p>';
    } else {
        feedback.innerHTML = `<p style="color: red;">Jawaban Anda salah. Jawaban yang benar: ${currentQuestion.answer}</p>`;
    }
}

function sendMessage() {
    const userMessage = document.getElementById('user-message').value;
    if (!userMessage) return;

    const chatHistory = document.getElementById('chat-history');
    chatHistory.innerHTML += `<p><strong>Anda:</strong> ${userMessage}</p>`;

    fetch('/api/chat', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({ message: userMessage })
    })
    .then(response => response.json())
    .then(data => {
        chatHistory.innerHTML += `<p><strong>AI:</strong> ${data.response}</p>`;
        chatHistory.scrollTop = chatHistory.scrollHeight;
    });

    document.getElementById('user-message').value = '';
}
