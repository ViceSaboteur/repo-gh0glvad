"""Data structure implementations."""


class Stack:
    """A simple stack implementation using a list."""

    def __init__(self):
        self._items = []

    def push(self, item):
        """Push an item onto the stack."""
        self._items.append(item)

    def pop(self):
        """Remove and return the top item."""
        if self.is_empty():
            raise IndexError("Pop from empty stack")
        return self._items.pop()

    def peek(self):
        """Return the top item without removing it."""
        if self.is_empty():
            raise IndexError("Peek at empty stack")
        return self._items[-1]

    def is_empty(self):
        """Check if the stack is empty."""
        return len(self._items) == 0

    def size(self):
        """Return the number of items in the stack."""
        return len(self._items)

    def clear(self):
        """Remove all items from the stack."""
        self._items.clear()

    def __contains__(self, item):
        """Check if an item is in the stack."""
        return item in self._items

    def __repr__(self):
        return f"Stack({self._items})"


class Queue:
    """A simple queue implementation using a list."""

    def __init__(self):
        self._items = []

    def enqueue(self, item):
        """Add an item to the back of the queue."""
        self._items.append(item)

    def dequeue(self):
        """Remove and return the front item."""
        if self.is_empty():
            raise IndexError("Dequeue from empty queue")
        return self._items.pop(0)

    def front(self):
        """Return the front item without removing it."""
        if self.is_empty():
            raise IndexError("Front of empty queue")
        return self._items[0]

    def is_empty(self):
        """Check if the queue is empty."""
        return len(self._items) == 0

    def size(self):
        """Return the number of items in the queue."""
        return len(self._items)

    def clear(self):
        """Remove all items from the queue."""
        self._items.clear()

    def __contains__(self, item):
        """Check if an item is in the queue."""
        return item in self._items

    def __repr__(self):
        return f"Queue({self._items})"


class LinkedListNode:
    """A node in a singly linked list."""

    def __init__(self, data, next_node=None):
        self.data = data
        self.next = next_node


class LinkedList:
    """A singly linked list implementation."""

    def __init__(self):
        self.head = None
        self._size = 0

    def append(self, data):
        """Append data to the end of the list."""
        new_node = LinkedListNode(data)
        if self.head is None:
            self.head = new_node
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = new_node
        self._size += 1

    def prepend(self, data):
        """Prepend data to the beginning of the list."""
        new_node = LinkedListNode(data, self.head)
        self.head = new_node
        self._size += 1

    def delete(self, data):
        """Delete the first occurrence of data."""
        if self.head is None:
            raise ValueError(f"{data} not found in list")
        if self.head.data == data:
            self.head = self.head.next
            self._size -= 1
            return
        current = self.head
        while current.next:
            if current.next.data == data:
                current.next = current.next.next
                self._size -= 1
                return
            current = current.next
        raise ValueError(f"{data} not found in list")

    def find(self, data):
        """Find the first node with the given data."""
        current = self.head
        while current:
            if current.data == data:
                return current
            current = current.next
        return None

    def to_list(self):
        """Convert the linked list to a Python list."""
        result = []
        current = self.head
        while current:
            result.append(current.data)
            current = current.next
        return result

    def size(self):
        """Return the number of elements."""
        return self._size

    def is_empty(self):
        """Check if the list is empty."""
        return self._size == 0

    def __contains__(self, data):
        """Check if data exists in the list."""
        return self.find(data) is not None

    def __repr__(self):
        return f"LinkedList({self.to_list()})"
