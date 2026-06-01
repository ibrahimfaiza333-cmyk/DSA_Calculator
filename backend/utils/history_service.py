import time
from backend.dsa import LinkedList

_history = LinkedList(max_size=50)

def add_entry(expression: str, result, postfix: str):
    entry = {
        'expression': expression,
        'result': result,
        'postfix': postfix,
        'timestamp': time.strftime('%I:%M:%S %p'),
    }
    _history.prepend(entry)
    return entry

def get_all() -> list:
    return _history.to_list()

def clear():
    _history.clear()