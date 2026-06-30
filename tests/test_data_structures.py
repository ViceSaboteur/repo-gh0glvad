"""Comprehensive tests for data_structures module."""

import pytest

from src.data_structures import LinkedList, Queue, Stack


class TestStack:
    def test_new_stack_is_empty(self):
        s = Stack()
        assert s.is_empty()
        assert s.size() == 0

    def test_push_and_pop(self):
        s = Stack()
        s.push(1)
        s.push(2)
        s.push(3)
        assert s.pop() == 3
        assert s.pop() == 2
        assert s.pop() == 1

    def test_peek_returns_top_without_removing(self):
        s = Stack()
        s.push("a")
        s.push("b")
        assert s.peek() == "b"
        assert s.size() == 2

    def test_pop_empty_raises(self):
        s = Stack()
        with pytest.raises(IndexError, match="empty stack"):
            s.pop()

    def test_peek_empty_raises(self):
        s = Stack()
        with pytest.raises(IndexError, match="empty stack"):
            s.peek()

    def test_size_updates(self):
        s = Stack()
        s.push(10)
        s.push(20)
        assert s.size() == 2
        s.pop()
        assert s.size() == 1

    def test_clear(self):
        s = Stack()
        s.push(1)
        s.push(2)
        s.clear()
        assert s.is_empty()
        assert s.size() == 0

    def test_contains(self):
        s = Stack()
        s.push(42)
        s.push(99)
        assert 42 in s
        assert 99 in s
        assert 0 not in s

    def test_repr(self):
        s = Stack()
        s.push(1)
        s.push(2)
        assert repr(s) == "Stack([1, 2])"

    def test_push_various_types(self):
        s = Stack()
        s.push(None)
        s.push("hello")
        s.push([1, 2])
        assert s.pop() == [1, 2]
        assert s.pop() == "hello"
        assert s.pop() is None


class TestQueue:
    def test_new_queue_is_empty(self):
        q = Queue()
        assert q.is_empty()
        assert q.size() == 0

    def test_enqueue_and_dequeue(self):
        q = Queue()
        q.enqueue("a")
        q.enqueue("b")
        q.enqueue("c")
        assert q.dequeue() == "a"
        assert q.dequeue() == "b"
        assert q.dequeue() == "c"

    def test_front(self):
        q = Queue()
        q.enqueue(10)
        q.enqueue(20)
        assert q.front() == 10
        assert q.size() == 2

    def test_dequeue_empty_raises(self):
        q = Queue()
        with pytest.raises(IndexError, match="empty queue"):
            q.dequeue()

    def test_front_empty_raises(self):
        q = Queue()
        with pytest.raises(IndexError, match="empty queue"):
            q.front()

    def test_size_updates(self):
        q = Queue()
        q.enqueue(1)
        q.enqueue(2)
        assert q.size() == 2
        q.dequeue()
        assert q.size() == 1

    def test_clear(self):
        q = Queue()
        q.enqueue(1)
        q.enqueue(2)
        q.clear()
        assert q.is_empty()

    def test_contains(self):
        q = Queue()
        q.enqueue("x")
        q.enqueue("y")
        assert "x" in q
        assert "z" not in q

    def test_repr(self):
        q = Queue()
        q.enqueue(1)
        q.enqueue(2)
        assert repr(q) == "Queue([1, 2])"

    def test_fifo_order(self):
        q = Queue()
        for i in range(5):
            q.enqueue(i)
        for i in range(5):
            assert q.dequeue() == i


class TestLinkedList:
    def test_new_list_is_empty(self):
        ll = LinkedList()
        assert ll.is_empty()
        assert ll.size() == 0

    def test_append(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        assert ll.to_list() == [1, 2, 3]
        assert ll.size() == 3

    def test_prepend(self):
        ll = LinkedList()
        ll.prepend(3)
        ll.prepend(2)
        ll.prepend(1)
        assert ll.to_list() == [1, 2, 3]
        assert ll.size() == 3

    def test_delete_head(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        ll.delete(1)
        assert ll.to_list() == [2, 3]
        assert ll.size() == 2

    def test_delete_middle(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        ll.delete(2)
        assert ll.to_list() == [1, 3]

    def test_delete_tail(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        ll.delete(3)
        assert ll.to_list() == [1, 2]

    def test_delete_not_found_raises(self):
        ll = LinkedList()
        ll.append(1)
        with pytest.raises(ValueError, match="not found"):
            ll.delete(99)

    def test_delete_from_empty_raises(self):
        ll = LinkedList()
        with pytest.raises(ValueError, match="not found"):
            ll.delete(1)

    def test_find_existing(self):
        ll = LinkedList()
        ll.append("a")
        ll.append("b")
        node = ll.find("b")
        assert node is not None
        assert node.data == "b"

    def test_find_not_existing(self):
        ll = LinkedList()
        ll.append("a")
        assert ll.find("z") is None

    def test_contains(self):
        ll = LinkedList()
        ll.append(10)
        ll.append(20)
        assert 10 in ll
        assert 30 not in ll

    def test_repr(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        assert repr(ll) == "LinkedList([1, 2])"

    def test_to_list_empty(self):
        ll = LinkedList()
        assert ll.to_list() == []

    def test_append_single_element(self):
        ll = LinkedList()
        ll.append(42)
        assert ll.to_list() == [42]
        assert ll.head.data == 42
        assert ll.head.next is None

    def test_mixed_append_prepend(self):
        ll = LinkedList()
        ll.append(2)
        ll.prepend(1)
        ll.append(3)
        ll.prepend(0)
        assert ll.to_list() == [0, 1, 2, 3]
