"""Turns the text a user typed into a list of tokens.

ROLE: Medium - Multi Input Handling

Your job: take a string like "3 + 4 * 2" and break it into a list of
numbers and operators that the evaluator can work with.

    tokenize("3 + 4 * 2")  ->  [3.0, "+", 4.0, "*", 2.0]
    tokenize("10/2")       ->  [10.0, "/", 2.0]
    tokenize("1.5 - 0.5")  ->  [1.5, "-", 0.5]

Rules:
  - Numbers become floats.
  - Operators stay as one-character strings: "+", "-", "*", "/".
  - Spaces should be ignored (and are optional).
  - Anything else (letters, "$", etc.) -> raise ValueError.

Stretch goals:
  - Negative numbers: "-3 + 2" -> [-3.0, "+", 2.0]
  - Catch bad sequences like "3 + + 4" or "3 +" -> raise ValueError

Done when: `python -m unittest tests.test_tokenizer` passes.
"""
import re

OPERATORS = {"+", "-", "*", "/"}

Token = float | str


def tokenize(expression: str) -> list[Token]:
    """Split an expression string into numbers and operators."""
    expression_list: list[Token] = []
    expression = "".join(expression.split())
    i = 0
    item = ""
    if isOperator(expression[0]):
        raise ValueError("Cannot begin with an operator.")
    if isOperator(expression[len(expression)-1]):
        raise ValueError("Cannot end with an operator.")
    while i < len(expression):
        current_char = expression[i]
        if (re.search(r"[^\d\/\*\+\-\.]", current_char) != None):
            raise ValueError
        if (isOperator(current_char)):
            if isOperator(expression[i-1]):
                # Would be better if it had a concept of negative numbers.
                raise ValueError("Cannot perform combined operation " + expression[i-1] + " and " + current_char)
            if item != "":
                expression_list.append(item)
            expression_list.append(current_char)
            item = ""
        else:
            item += current_char
        i += 1
    expression_list.append(current_char)
    return expression_list

def isOperator(character: str) -> bool:
    return re.search(r"[\/\*\+\-]", character) != None