import random
import sys
import os

# Add the generators directory to the path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'generators'))

# Import the dynamic generators
from generators.limit_generator import LimitGenerator
from generators.integral_generator import IntegralGenerator
from generators.differential_generator import DifferentialGenerator

# Initialize generators
limit_gen = LimitGenerator()
integral_gen = IntegralGenerator()
differential_gen = DifferentialGenerator()

def shuffle_options(question_data):
    """Shuffle answer options to make correct answer appear in random position"""
    options = question_data["options"]
    correct_answer = question_data["answer"]
    
    # Find the index of the correct answer
    correct_index = options.index(correct_answer)
    
    # Create list of indices and shuffle them
    indices = list(range(len(options)))
    random.shuffle(indices)
    
    # Create new shuffled options
    shuffled_options = [options[i] for i in indices]
    
    # Find new index of correct answer
    new_correct_index = shuffled_options.index(correct_answer)
    
    return {
        "question": question_data["question"],
        "options": shuffled_options,
        "answer": correct_answer,
        "correct_index": new_correct_index + 1  # 1-based index for display
    }

# Function to generate dynamic questions for each topic
def get_dynamic_question(topic):
    """Generate a new question dynamically based on topic"""
    if topic == "limit":
        question = limit_gen.generate_question()
    elif topic == "integral":
        question = integral_gen.generate_question()
    elif topic == "differential":
        question = differential_gen.generate_question()
    else:
        return None
    
    # Shuffle the options to randomize correct answer position
    return shuffle_options(question)

# Backward compatibility - can still use for testing
def get_random_question(topic):
    """Legacy function - now uses dynamic generation"""
    return get_dynamic_question(topic)

# Function to generate multiple questions for practice
def generate_question_set(topic, count=5):
    """Generate a set of unique questions for practice"""
    questions = []
    for _ in range(count):
        questions.append(get_dynamic_question(topic))
    return questions

# Function to get question statistics
def get_question_stats(topic):
    """Get statistics about generated questions"""
    stats = {
        "topic": topic,
        "templates_used": 0,
        "unique_questions": 0
    }
    
    if topic == "limit":
        stats["templates_used"] = len(limit_gen.templates)
    elif topic == "integral":
        stats["templates_used"] = len(integral_gen.templates)
    elif topic == "differential":
        stats["templates_used"] = len(differential_gen.templates)
    
    return stats
