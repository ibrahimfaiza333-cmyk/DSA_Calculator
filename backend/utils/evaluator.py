import re
from backend.dsa import Stack, Queue
from backend.utils.operator_table import operator_table

def infix_to_postfix(tokens: list) -> list:
    from backend.dsa import Queue, Stack
    output_queue = Queue()
    op_stack = Stack()

    for token in tokens:
        if re.match(r'^\d+\.?\d*$', token):
            output_queue.enqueue(token)
        elif operator_table.has(token):
            info = operator_table.get(token)
            while (not op_stack.is_empty()
                   and op_stack.peek() != '('
                   and operator_table.has(op_stack.peek())):
                top_info = operator_table.get(op_stack.peek())
                if (top_info['precedence'] > info['precedence']
                        or (top_info['precedence'] == info['precedence']
                            and info['associativity'] == 'L')):
                    output_queue.enqueue(op_stack.pop())
                else:
                    break
            op_stack.push(token)
        elif token == '(':
            op_stack.push(token)
        elif token == ')':
            while not op_stack.is_empty() and op_stack.peek() != '(':
                output_queue.enqueue(op_stack.pop())
            if op_stack.is_empty():
                raise ValueError("Mismatched parentheses")
            op_stack.pop()

    while not op_stack.is_empty():
        top = op_stack.pop()
        if top == '(':
            raise ValueError("Mismatched parentheses")
        output_queue.enqueue(top)

    return output_queue.to_list()


def evaluate_postfix(postfix_tokens: list):
    eval_stack = Stack()

    for token in postfix_tokens:
        if re.match(r'^\d+\.?\d*$', token):
            eval_stack.push(float(token))
        else:
            if eval_stack.size() < 2:
                raise ValueError("Invalid expression")
            b = eval_stack.pop()
            a = eval_stack.pop()
            if token == '+':
                eval_stack.push(a + b)
            elif token == '-':
                eval_stack.push(a - b)
            elif token == '*':
                eval_stack.push(a * b)
            elif token == '/':
                if b == 0:
                    raise ZeroDivisionError("Division by zero is not allowed")
                eval_stack.push(a / b)
            elif token == '^':
                eval_stack.push(a ** b)

    if eval_stack.size() != 1:
        raise ValueError("Invalid expression")

    result = eval_stack.pop()
    return int(result) if result == int(result) else round(result, 6)