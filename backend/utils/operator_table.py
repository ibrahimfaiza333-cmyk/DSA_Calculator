from backend.dsa import HashTable

operator_table = HashTable()

_OPERATORS = {
    '+': {'precedence': 1, 'associativity': 'L'},
    '-': {'precedence': 1, 'associativity': 'L'},
    '*': {'precedence': 2, 'associativity': 'L'},
    '/': {'precedence': 2, 'associativity': 'L'},
    '^': {'precedence': 3, 'associativity': 'R'},
}

for op, info in _OPERATORS.items():
    operator_table.set(op, info)