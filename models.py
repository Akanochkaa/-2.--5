class Student:
    """
    Представляет ученика.
    """

    def __init__(self, surname: str, order: int):
        self.surname = surname
        self.rating = 0
        self.order = order

    def increase_rating(self):
        """
        Увеличивает рейтинг ученика.
        """
        self.rating += 1


class Node:
    """
    Узел двусвязного циклического списка.
    """

    def __init__(self, student: Student):
        self.student = student
        self.next = None
        self.prev = None


class CircularDoublyLinkedList:
    """
    Двусвязный циклический список.
    """

    def __init__(self):
        self.head = None
        self.size = 0

    def append(self, student: Student):
        """
        Добавляет ученика в конец списка.
        """
        new_node = Node(student)

        if not self.head:
            self.head = new_node
            new_node.next = new_node
            new_node.prev = new_node
        else:
            tail = self.head.prev

            tail.next = new_node
            new_node.prev = tail

            new_node.next = self.head
            self.head.prev = new_node

        self.size += 1

    def get_head(self):
        """
        Возвращает голову списка.
        """
        return self.head

    def to_list(self):
        """
        Преобразует список в обычный список.
        """
        if not self.head:
            return []

        result = []
        current = self.head

        while True:
            result.append(current.student)
            current = current.next

            if current == self.head:
                break

        return result