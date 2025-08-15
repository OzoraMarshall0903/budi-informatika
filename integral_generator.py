import random

class IntegralGenerator:
    def __init__(self):
        self.templates = [
            self.polynomial_integral,
            self.trigonometric_integral,
            self.exponential_integral,
            self.rational_integral,
            self.definite_integral
        ]
    
    def polynomial_integral(self):
        """Generate polynomial integral questions"""
        power = random.randint(1, 4)
        coeff = random.randint(1, 5)
        
        question = f"Berapakah integral dari {coeff}x^{power} dx?"
        
        new_power = power + 1
        new_coeff = coeff / new_power
        
        if new_coeff.is_integer():
            new_coeff = int(new_coeff)
        
        answer = f"{new_coeff}x^{new_power} + C"
        
        # Generate wrong options
        wrong1 = f"{coeff}x^{new_power} + C"
        wrong2 = f"{coeff}x^{power+1}/{(power+2)} + C"
        wrong3 = f"{coeff*(power+1)}x^{power} + C"
        
        options = [answer, wrong1, wrong2, wrong3]
        random.shuffle(options)
        
        return {
            "question": question,
            "options": options,
            "answer": answer
        }
    
    def trigonometric_integral(self):
        """Generate trigonometric integral questions"""
        func = random.choice(['sin', 'cos', 'sec²'])
        
        if func == 'sin':
            question = "Berapakah integral dari sin(x) dx?"
            answer = "-cos(x) + C"
            wrong_options = ["cos(x) + C", "sin(x) + C", "-sin(x) + C"]
        elif func == 'cos':
            question = "Berapakah integral dari cos(x) dx?"
            answer = "sin(x) + C"
            wrong_options = ["-sin(x) + C", "cos(x) + C", "-cos(x) + C"]
        else:  # sec²
            question = "Berapakah integral dari sec²(x) dx?"
            answer = "tan(x) + C"
            wrong_options = ["-tan(x) + C", "sec(x) + C", "cot(x) + C"]
        
        options = [answer] + wrong_options
        random.shuffle(options)
        
        return {
            "question": question,
            "options": options,
            "answer": answer
        }
    
    def exponential_integral(self):
        """Generate exponential integral questions"""
        base = random.choice(['e', '2', '3'])
        coeff = random.randint(1, 4)
        
        if base == 'e':
            question = f"Berapakah integral dari {coeff}e^x dx?"
            answer = f"{coeff}e^x + C"
            wrong_options = [f"e^x + C", f"{coeff}e^{coeff}x + C", f"{coeff}x e^x + C"]
        else:
            question = f"Berapakah integral dari {coeff}^{base}x dx?"
            answer = f"{coeff}^{base}x/ln({base}) + C"
            wrong_options = [f"{base}^{coeff}x + C", f"{coeff}{base}^x + C", f"{base}^{coeff}x/ln({coeff}) + C"]
        
        options = [answer] + wrong_options
        random.shuffle(options)
        
        return {
            "question": question,
            "options": options,
            "answer": answer
        }
    
    def rational_integral(self):
        """Generate rational function integral questions"""
        power = random.randint(1, 3)
        
        question = f"Berapakah integral dari 1/x^{power} dx?"
        
        if power == 1:
            answer = "ln|x| + C"
            wrong_options = ["1/x + C", "ln(x) + C", "x + C"]
        else:
            new_power = -power + 1
            coeff = 1 / new_power
            answer = f"{coeff}x^{new_power} + C"
            wrong_options = [f"ln|x| + C", f"x^{new_power} + C", f"1/x^{power+1} + C"]
        
        options = [answer] + wrong_options
        random.shuffle(options)
        
        return {
            "question": question,
            "options": options,
            "answer": answer
        }
    
    def definite_integral(self):
        """Generate definite integral questions"""
        func = random.choice(['x', 'x²', 'x³'])
        a = random.randint(1, 3)
        b = random.randint(a+1, 5)
        
        question = f"Berapakah integral dari {func} dari {a} sampai {b}?"
        
        if func == 'x':
            # Integral x dx = x²/2
            value = (b**2 - a**2) / 2
            answer = str(value)
            wrong_options = [str(b-a), str((b**2 + a**2)/2), str(b**2 - a**2)]
        elif func == 'x²':
            # Integral x² dx = x³/3
            value = (b**3 - a**3) / 3
            answer = str(round(value, 2))
            wrong_options = [str(b-a), str((b**3 + a**3)/3), str(b**3 - a**3)]
        else:  # x³
            # Integral x³ dx = x⁴/4
            value = (b**4 - a**4) / 4
            answer = str(round(value, 2))
            wrong_options = [str(b-a), str((b**4 + a**4)/4), str(b**4 - a**4)]
        
        options = [answer] + wrong_options
        random.shuffle(options)
        
        return {
            "question": question,
            "options": options,
            "answer": answer
        }
    
    def generate_question(self):
        """Generate a random integral question"""
        generator = random.choice(self.templates)
        return generator()
