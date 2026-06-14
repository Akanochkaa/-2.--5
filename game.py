from models import Student, CircularDoublyLinkedList
from random_gen import SimpleRandom


class Game:
    """Управляет игровым процессом."""

    def __init__(self):
        """Создает объект игры."""
        self.students = CircularDoublyLinkedList()
        self.current = None
        self.generator = SimpleRandom()

    def load_players(self, filename):
        """Загружает учеников из файла."""
        try:
            with open(filename, "r", encoding="utf-8") as file:
                surnames = [
                    line.strip()
                    for line in file
                    if line.strip()
                ]
        except FileNotFoundError as error:
            raise FileNotFoundError(
                "Файл не найден."
            ) from error

        if not surnames:
            raise ValueError("Файл пуст.")

        for index, surname in enumerate(surnames):
            self.students.append(
                Student(surname, index)
            )

        self.current = self.students.get_head()

    def add_player_manual(self, surname):
        """Добавляет ученика вручную."""
        order = self.students.size

        self.students.append(
            Student(surname, order)
        )

        if self.current is None:
            self.current = self.students.get_head()

    def clear_players(self):
        """Удаляет всех учеников."""
        self.students = CircularDoublyLinkedList()
        self.current = None

    def play_round(self, round_number):
        """Выполняет один раунд игры."""
        number = 0

        while number == 0:
            number = self.generator.randint(-10, 10)

        start_student = self.current.student.surname
        player = self.current

        for _ in range(abs(number) - 1):
            if number > 0:
                player = player.next
            else:
                player = player.prev

        player.student.increase_rating()

        result = {
            "round": round_number,
            "start": start_student,
            "number": number,
            "direction": (
                "по часовой стрелке"
                if number > 0
                else "против часовой стрелки"
            ),
            "steps": abs(number),
            "student": player.student.surname,
            "rating": player.student.rating,
        }

        if number > 0:
            self.current = player.next
        else:
            self.current = player.prev

        return result

    def get_sorted_rating(self):
        """
        Возвращает список учеников, отсортированных по убыванию рейтинга.
        При равном рейтинге сохраняется порядок добавления.
        """
        students = self.students.to_list()

        if not students:
            return students

        for i in range(1, len(students)):
            current = students[i]
            j = i - 1

            while (
                j >= 0
                and (
                    students[j].rating < current.rating
                    or (
                        students[j].rating == current.rating
                        and students[j].order > current.order
                    )
                )
            ):
                students[j + 1] = students[j]
                j -= 1

            students[j + 1] = current

        return students

    def has_players(self):
        """Проверяет наличие учеников."""
        return self.students.size > 0

    def players_count(self):
        """Возвращает количество учеников."""
        return self.students.size

    def get_players_list(self):
        """Возвращает список фамилий учеников."""
        return [
            student.surname
            for student in self.students.to_list()
        ]