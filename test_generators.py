from quiz import get_dynamic_question

print('=== SAMPLE GENERATED QUESTIONS ===')
print()

for topic in ['limit', 'integral', 'differential']:
    print(f'{topic.upper()} QUESTION:')
    question = get_dynamic_question(topic)
    print(f"Soal: {question['question']}")
    print("Pilihan:")
    for i, option in enumerate(question['options'], 1):
        print(f"  {i}. {option}")
    print(f"Jawaban benar: {question['answer']}")
    print("-" * 50)
    print()
