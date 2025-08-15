import random
import math

class DifferentialGenerator:
    def __init__(self):
        self.templates = [
            self.polynomial_derivative,
            self.trigonometric_derivative,
            self.exponential_derivative,
            self.product_rule,
            self.chain_rule
        ]
    
    def polynomial_derivative(self):
        """Generate polynomial derivative questions"""
        power = random.randint(2, 5)
        coeff = random.randint(1, 6)
        
        question = f"Berapakah turunan dari f(x) = {coeff}x^{power}?"
        
        new_coeff = coeff * power
        new_power = power - 1
        
        if new_power == 1:
            answer = f"{new_coeff}x"
        elif new_power == 0:
            answer = str(new_coeff)
        else:
            answer = f"{new_coeff}x^{new_power}"
        
        # Generate wrong options
        wrong1 = f"{coeff}x^{new_power}"
        wrong2 = f"{new_coeff}x^{power}"
        wrong3 = f"{coeff*power}x^{power+1}"
        
        options = [answer, wrong1, wrong2, wrong3]
        random.shuffle(options)
        
        return {
            "question": question,
            "options": options,
            "answer": answer
        }
    
    def trigonometric_derivative(self):
        """Generate trigonometric derivative questions"""
        func = random.choice(['sin', 'cos', 'tan', 'sin²', 'cos²'])
        
        if func == 'sin':
            question = "Berapakah turunan dari sin(x)?"
            answer = "cos(x)"
            wrong_options = ["-cos(x)", "sin(x)", "-sin(x)"]
        elif func == 'cos':
            question = "Berapakah turunan dari cos(x)?"
            answer = "-sin(x)"
            wrong_options = ["sin(x)", "cos(x)", "-cos(x)"]
        elif func == 'tan':
            question = "Berapakah turunan dari tan(x)?"
            answer = "sec²(x)"
            wrong_options = ["-sec²(x)", "tan(x)", "sec(x)"]
        elif func == 'sin²':
            question = "Berapakah turunan dari sin²(x)?"
            answer = "2sin(x)cos(x)"
            wrong_options = ["cos²(x)", "sin(2x)", "2cos(x)"]
        else:  # cos²
            question = "Berapakah turunan dari cos²(x)?"
            answer = "-2sin(x)cos(x)"
            wrong_options = ["sin²(x)", "-sin(2x)", "-2cos(x)"]
        
        options = [answer] + wrong_options
        random.shuffle(options)
        
        return {
            "question": question,
            "options": options,
            "answer": answer
        }
    
    def exponential_derivative(self):
        """Generate exponential derivative questions"""
        base = random.choice(['e', '2', '3'])
        coeff = random.randint(1, 4)
        power = random.randint(1, 3)
        
        if base == 'e':
            if power == 1:
                question = f"Berapakah turunan dari f(x) = {coeff}e^x?"
                answer = f"{coeff}e^x"
                wrong_options = [f"e^x", f"{coeff}x e^x", f"{coeff}e^{coeff}x"]
            else:
                question = f"Berapakah turunan dari f(x) = {coeff}e^{power}x?"
                answer = f"{coeff * power}e^{power}x"
                wrong_options = [f"{coeff}e^{power}x", f"{coeff}e^{power-1}x", f"{coeff * power}e^{power-1}x"]
        else:
            question = f"Berapakah turunan dari f(x) = {base}^{power}x?"
            answer = f"{power * math.log(base)} * {base}^{power}x"
            wrong_options = [f"{base}^{power}x", f"{power}{base}^{power-1}x", f"{base}^{power}x * ln({base})"]
        
        options = [answer] + wrong_options
        random.shuffle(options)
        
        return {
            "question": question,
            "options": options,
            "answer": answer
        }
    
    def product_rule(self):
        """Generate product rule questions"""
        a = random.randint(1, 4)
        b = random.randint(1, 4)
        
        question = f"Berapakah turunan dari f(x) = {a}x * {b}x²?"
        
        # f(x) = abx³, f'(x) = 3abx²
        answer = f"{3 * a * b}x²"
        
        wrong_options = [
            f"{a * b}x²",
            f"{a * b}x³",
            f"{a + b}x²"
        ]
        
        options = [answer] + wrong_options
        random.shuffle(options)
        
        return {
            "question": question,
            "options": options,
            "answer": answer
        }
    
    def chain_rule(self):
        """Generate chain rule questions"""
        outer = random.choice(['sin', 'cos', 'tan'])
        inner = random.choice(['2x', '3x', 'x²'])
        
        if inner == 'x²':
            question = f"Berapakah turunan dari f(x) = {outer}(x²)?"
            
            if outer == 'sin':
                answer = "2x cos(x²)"
                wrong_options = ["cos(x²)", "2x sin(x²)", "cos(2x)"]
            elif outer == 'cos':
                answer = "-2x sin(x²)"
                wrong_options = ["-sin(x²)", "2x cos(x²)", "-sin(2x)"]
            else:  # tan
                answer = "2x sec²(x²)"
                wrong_options = ["sec²(x²)", "2x tan(x²)", "sec²(2x)"]
        else:
            coeff = int(inner[0])
            question = f"Berapakah turunan dari f(x) = {outer}({inner})?"
            
            if outer == 'sin':
                answer = f"{coeff}cos({inner})"
                wrong_options = [f"cos({inner})", f"{coeff}sin({inner})", f"cos({coeff}x)"]
            elif outer == 'cos':
                answer = f"-{coeff}sin({inner})"
                wrong_options = [f"-sin({inner})", f"{coeff}cos({inner})", f"-sin({coeff}x)"]
            else:  # tan
                answer = f"{coeff}sec²({inner})"
                wrong_options = [f"sec²({inner})", f"{coeff}tan({inner})", f"sec²({coeff}x)"]
        
        options = [answer] + wrong_options
        random.shuffle(options)
        
        return {
            "question": question,
            "options": options,
            "answer": answer
        }
    
    def generate_question(self):
        """Generate a random differential question"""
        generator = random.choice(self.templates)
        return generator()
