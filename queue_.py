"""Реализация очереди (FIFO) на списке"""


class Queue:

    def __init__(self):
        self._items = []

    def enqueue(self, item):
        """Добавляет элемент в конец очереди."""
        self._items.append(item)

    def dequeue(self):
        """Удаляет и возвращает первый элемент очереди.
        Выбрасывает IndexError, если очередь пуста.
        """
        if self.is_empty():
            raise IndexError("dequeue из пустой очереди")
        return self._items.pop(0)

    def is_empty(self):
        """Возвращает True, если очередь пуста."""
        return len(self._items) == 0

    def peek(self):
        """Возвращает первый элемент очереди без удаления.
        Выбрасывает IndexError, если очередь пуста.
        """
        if self.is_empty():
            raise IndexError("peek из пустой очереди")
        return self._items[0]

    def __len__(self):
        return len(self._items)

    def __repr__(self):
        return f"Queue({self._items!r})"


if __name__ == "__main__":
    q = Queue()
    print("Пуста ли очередь?", q.is_empty())
    for value in [1, 2, 3]:
        q.enqueue(value)
    print("Очередь:", q)
    print("Первый элемент (peek):", q.peek())
    print("Достаём:", q.dequeue())
    print("Очередь после dequeue:", q)
    print("Пуста ли очередь?", q.is_empty())
