class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


_Node = Node


class LinkedQueue:
    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0

    def is_empty(self):
        return self._size == 0

    def size(self):
        return self._size

    def enqueue(self, value):
        node = Node(value)
        if self.tail is None:
            self.head = node
            self.tail = node
        else:
            self.tail.next = node
            self.tail = node
        self._size += 1

    def dequeue(self):
        if self.is_empty():
            raise IndexError("hàng đợi rỗng")
        value = self.head.value
        self.head = self.head.next
        self._size -= 1
        if self.head is None:
            self.tail = None
        return value

    def peek(self):
        if self.is_empty():
            raise IndexError("hàng đợi rỗng")
        return self.head.value

    def to_list(self):
        result = []
        current = self.head
        while current is not None:
            result.append(current.value)
            current = current.next
        return result

    def roi_hang(self, value):
        if self.is_empty():
            return False

        if self.head.value == value:
            self.dequeue()
            return True

        previous = self.head
        current = self.head.next
        while current is not None:
            if current.value == value:
                previous.next = current.next
                if current is self.tail:
                    self.tail = previous
                self._size -= 1
                return True
            previous = current
            current = current.next
        return False


class LinkedStack:
    def __init__(self):
        self.head = None
        self._size = 0

    def is_empty(self):
        return self._size == 0

    def size(self):
        return self._size

    def push(self, value):
        node = Node(value)
        node.next = self.head
        self.head = node
        self._size += 1

    def pop(self):
        if self.is_empty():
            raise IndexError("ngăn xếp rỗng")
        value = self.head.value
        self.head = self.head.next
        self._size -= 1
        return value

    def peek(self):
        if self.is_empty():
            raise IndexError("ngăn xếp rỗng")
        return self.head.value

    def clear(self):
        self.head = None
        self._size = 0
