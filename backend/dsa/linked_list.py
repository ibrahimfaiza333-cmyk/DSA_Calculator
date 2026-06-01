class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self, max_size=50):
        self.head = None
        self._size = 0
        self._max = max_size

    def prepend(self, data):
        node = Node(data)
        node.next = self.head
        self.head = node
        self._size += 1
        if self._size > self._max:
            self._trim()

    def _trim(self):
        cur = self.head
        for _ in range(self._max - 1):
            if cur.next is None:
                return
            cur = cur.next
        cur.next = None
        self._size = self._max

    def to_list(self):
        result = []
        cur = self.head
        while cur:
            result.append(cur.data)
            cur = cur.next
        return result

    def clear(self):
        self.head = None
        self._size = 0