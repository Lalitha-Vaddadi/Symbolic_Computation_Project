from sympy import symbols, simplify, expand, factor, trigsimp
from sympy.parsing.sympy_parser import parse_expr, standard_transformations, implicit_multiplication_application

# Declare multiple variables for multivariate support
x, y, z, a, b, c = symbols('x y z a b c')

class SymbolicEnv:
    def __init__(self):
        self.expression = None
        self.steps = []
        self.local_vars = {'x': x, 'y': y, 'z': z, 'a': a, 'b': b, 'c': c}

    def set_expression(self, expr_str):
        try:
            transformations = (standard_transformations + (implicit_multiplication_application,))
            parsed_expr = parse_expr(expr_str, evaluate=False, transformations=transformations, local_dict=self.local_vars)
            self.steps = [f"Original: {parsed_expr}"]

            # Show evaluation of symbolic operations like diff(), integrate()
            evaluated = parsed_expr.doit()
            if evaluated != parsed_expr:
                self.steps.append(f"Evaluate diff/integrate: {evaluated}")

            self.expression = evaluated
            return True
        except Exception as e:
            print(f"Invalid expression: {e}")
            return False

    def simplify_sequence(self):
        expr = self.expression

        expanded = expand(expr)
        if expanded != expr:
            self.steps.append(f"Expand: {expanded}")
            expr = expanded

        factored = factor(expr)
        if factored != expr:
            self.steps.append(f"Factor: {factored}")
            expr = factored

        triged = trigsimp(expr)
        if triged != expr:
            self.steps.append(f"Trig Simplify: {triged}")
            expr = triged

        simplified = simplify(expr)
        if simplified != expr:
            self.steps.append(f"Simplify: {simplified}")
            expr = simplified

        self.expression = expr
        return expr

    def show_steps(self):
        return self.steps
