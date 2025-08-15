import random
import math

class LimitGenerator:
    def __init__(self):
        self.templates = [
            self.polynomial_limit,
            self.rational_limit,
            self.trigonometric_limit,
            self.infinite_limit,
            self.removable_discontinuity
        ]
    
    def polynomial_limit(self):
        """Generate polynomial limit questions"""
        a = random.randint(1, 5)
        b = random.randint(-5, 5)
        c = random.randint(-3, 3)
        x_val = random.randint(-3, 3)
        
        # f(x) = ax^2 + bx + c
        question = f"Berapakah limit dari f(x) = {a}x² + {b}x + {c} saat x mendekati {x_val}?"
        
        # Calculate actual limit
        limit_value = a * (x_val ** 2) + b * x_val + c
        
        options = [
            str(limit_value),
            str(limit_value + random.randint(1, 3)),
            str(limit_value - random.randint(1, 3)),
            str(limit_value + random.randint(-2, 2))
        ]
        
        # Ensure unique options
        options = list(set(options))
        while len(options) < 4:
            options.append(str(limit_value + random.randint(-5, 5)))
        
        random.shuffle(options)
        
        return {
            "question": question,
            "options": options[:4],
            "answer": str(limit_value)
        }
    
    def rational_limit(self):
        """Generate rational function limit questions"""
        # Create removable discontinuity
        a = random.randint(1, 3)
        b = random.randint(1, 3)
        x_val = random.randint(-3, 3)
        
        # (x^2 - a^2)/(x - a) = x + a
        question = f"Berapakah limit dari (x² - {a**2})/(x - {a}) saat x mendekati {a}?"
        
        limit_value = a + a  # x + a evaluated at x = a
        
        options = [
            str(limit_value),
            str(2 * a),
            str(a),
            str(a ** 2)
        ]
        
        random.shuffle(options)
        
        return {
            "question": question,
            "options": options,
            "answer": str(limit_value)
        }
    
    def trigonometric_limit(self):
        """Generate trigonometric limit questions"""
        angle = random.choice([0, math.pi/6, math.pi/4, math.pi/3, math.pi/2])
        func = random.choice(['sin', 'cos', 'tan'])
        
        if func == 'sin':
            question = f"Berapakah limit dari sin(x) saat x mendekati {int(angle * 180/math.pi)}°?"
            limit_value = math.sin(angle)
        elif func == 'cos':
            question = f"Berapakah limit dari cos(x) saat x mendekati {int(angle * 180/math.pi)}°?"
            limit_value = math.cos(angle)
        else:
            question = f"Berapakah limit dari tan(x) saat x mendekati {int(angle * 180/math.pi)}°?"
            limit_value = math.tan(angle)
        
        options = [
            str(round(limit_value, 3)),
            str(round(limit_value + 0.5, 3)),
            str(round(limit_value - 0.5, 3)),
            str(round(limit_value * 2, 3))
        ]
        
        random.shuffle(options)
        
        return {
            "question": question,
            "options": options,
            "answer": str(round(limit_value, 3))
        }
    
    def infinite_limit(self):
        """Generate infinite limit questions"""
        degree = random.randint(1, 3)
        leading_coeff = random.randint(1, 5)
        
        question = f"Berapakah limit dari {leading_coeff}x^{degree} saat x mendekati infinity?"
        
        if degree > 0:
            limit_value = "Infinity"
        else:
            limit_value = str(leading_coeff)
        
        options = ["Infinity", "0", str(leading_coeff), "Tidak ada"]
        
        return {
            "question": question,
            "options": options,
            "answer": limit_value
        }
    
    def removable_discontinuity(self):
        """Generate removable discontinuity questions"""
        a = random.randint(1, 4)
        b = random.randint(1, 4)
        
        # (x^2 - (a+b)x + ab)/(x-a) = x-b
        question = f"Berapakah limit dari (x² - {a+b}x + {a*b})/(x - {a}) saat x mendekati {a}?"
        
        limit_value = a - b
        
        options = [
            str(limit_value),
            str(a + b),
            str(a * b),
            str(a)
        ]
        
        random.shuffle(options)
        
        return {
            "question": question,
            "options": options,
            "answer": str(limit_value)
        }
    
    def generate_question(self):
        """Generate a random limit question"""
        generator = random.choice(self.templates)
        return generator()
