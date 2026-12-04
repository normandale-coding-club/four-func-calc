"""Evaluates a list of tokens, respecting order of operations.

ROLE: Medium - Order of Operations

Your job: take a token list (made by tokenizer.py) and compute the answer.
Multiplication and division happen BEFORE addition and subtraction,
and operators of the same level go left to right.

    evaluate([3.0, "+", 4.0, "*", 2.0])  ->  11.0   (not 14.0!)
    evaluate([8.0, "/", 2.0, "/", 2.0])  ->  2.0    (left to right)

Use the functions from operations.py to do the actual math -
don't use Python's + - * / directly on the numbers.

Hint: one approach is two passes over the list - first collapse all
* and /, then work through the + and -.

Invalid token lists (e.g. empty, or [3.0, "+"]) -> raise ValueError.

Stretch goal: support parentheses "(" and ")" (coordinate with the
tokenizer person!).

Done when: `python -m unittest tests.test_evaluator` passes.
"""

from calculator import operations
from calculator.tokenizer import Token

# Maps each operator symbol to the function that performs it.
OPERATIONS = {
    "+": operations.add,
    "-": operations.subtract,
    "*": operations.multiply,
    "/": operations.divide,
}

# Checks if a symbol is one of the valid operators.
def is_math_symbol(x) -> bool:
    if x == "+" or x == "-" or x == "*" or x == "/":
        return True
    else:
        return False

def evaluate(tokens: list[Token]) -> float:
    num = 0

    # If list is empty or ends with a hanging operator, raise ValueError.
    if len(tokens) == 0:
        raise ValueError
    if is_math_symbol(tokens[-1]):
        raise ValueError
    # Checks to see if every even index is a number and every odd index is a operator.
    for i in range(0, len(tokens)):
        if is_math_symbol(tokens[i]) == False and i % 2 != 0:
            print(i, tokens[i])
            raise ValueError
        if is_math_symbol(tokens[i]) and i % 2 == 0:
            print(i, tokens[i])
            raise ValueError
    # While operators are still in tokens, keep looping through the 2 loops
    while "+" in tokens or "-" in tokens or "*" in tokens or "/" in tokens:

        # Loops from left to right collapsing the * and / signs
        for i in range(0, len(tokens)):
            if len(tokens) - 1 >= i:
                if tokens[i] == "*":
                    num = operations.multiply(tokens[i - 1], tokens[i + 1])
                    # It pops the current index twice because i + 1 becomes i after the other items slide over.
                    tokens.pop(i)
                    tokens.pop(i)
                    tokens.pop(i - 1)
                    # Removes operators after use then puts the solution in its place
                    tokens.insert(i - 1, num)
                elif tokens[i] == "/":
                    num = operations.divide(tokens[i - 1], tokens[i + 1])
                    # It pops the current index twice because i + 1 becomes i after the other items slide over.
                    tokens.pop(i)
                    tokens.pop(i)
                    tokens.pop(i - 1)
                    # Removes operators after use then puts the solution in its place
                    tokens.insert(i - 1, num)

        # Loops from left to right collapsing the + and - signs
        for i in range(0, len(tokens)):
            if  len(tokens) - 1 >= i:
                if tokens[i] == "+":
                    num = operations.add(tokens[i - 1], tokens[i + 1])
                    # It pops the current index twice because i + 1 becomes i after the other items slide over.
                    tokens.pop(i)
                    tokens.pop(i)
                    tokens.pop(i - 1)
                    # Removes operators after use then puts the solution in its place
                    tokens.insert(i - 1, num)
                elif tokens[i] == "-":
                    num = operations.subtract(tokens[i - 1], tokens[i + 1])
                    # It pops the current index twice because i + 1 becomes i after the other items slide over.
                    tokens.pop(i)
                    tokens.pop(i)
                    tokens.pop(i - 1)
                    # Removes operators after use then puts the solution in its place
                    tokens.insert(i - 1, num)
    # Returns the 1st index if it exists, if not just print empty list.
    if len(tokens) >= 1:
        return tokens[0]
    else:
        return tokens
            

