from game import Game


def input_int(prompt, min_val=None, max_val=None):
    """Безопасный ввод целого числа с проверкой диапазона."""
    while True:
        try:
            value = int(input(prompt))

            if min_val is not None and value < min_val:
                print(f"Ошибка: введите число не менее {min_val}.")
                continue

            if max_val is not None and value > max_val:
                print(f"Ошибка: введите число не более {max_val}.")
                continue

            return value

        except ValueError:
            print("Ошибка: введите целое число.")


def show_welcome():
    """Показывает приветствие и правила игры."""
    print("=" * 60)
    print("ДОБРО ПОЖАЛОВАТЬ В ИГРУ 'ДОБРЫЕ ДЕЛА'")
    print("=" * 60)
    print()

    print("Правила игры:")
    print("1. Ученики встают в круг")
    print("2. Каждый раунд генерируется случайное число от -10 до 10")
    print("3. Если число положительное - движение по часовой стрелке")
    print("4. Если отрицательное - против часовой стрелки")
    print("5. Ученик, на котором остановился счёт, получает +1 к рейтингу")
    print("6. Игра продолжается заданное количество раундов")
    print("7. В конце выводится рейтинг учеников")

    print()
    print("=" * 60)


def show_menu():
    """Отображает главное меню."""
    print()
    print("-" * 60)
    print("ГЛАВНОЕ МЕНЮ")
    print("-" * 60)
    print("1. Загрузить учеников из файла")
    print("2. Ввести учеников вручную")
    print("3. Запустить игру")
    print("4. Показать текущий рейтинг")
    print("5. Очистить список учеников")
    print("6. Выход")
    print("-" * 60)


def load_from_file(game):
    """Загружает учеников из файла."""
    filename = input("\nВведите имя файла: ")

    try:
        game.load_players(filename)

        print(f"\n(OK) Загружено учеников: {game.players_count()}")
        print("Список учеников:")

        for index, surname in enumerate(game.get_players_list(), 1):
            print(f"  {index}. {surname}")

    except FileNotFoundError:
        print(f"\n(ОШИБКА) Файл '{filename}' не найден.")

    except ValueError as error:
        print(f"\n(ОШИБКА) {error}")

    except Exception as error:
        print(f"\n(ОШИБКА) При чтении файла: {error}")


def manual_input(game):
    """Ручной ввод учеников."""
    print("\n--- РУЧНОЙ ВВОД УЧЕНИКОВ ---")
    print("Введите фамилии учеников (по одной).")
    print("Для завершения введите пустую строку или 'end':")

    count = 1

    while True:
        surname = input(f"Ученик {count}: ").strip()

        if surname == "" or surname.lower() == "end":

            if count == 1:
                print("(ОШИБКА) Нужно ввести хотя бы одного ученика.")
                continue

            break

        game.add_player_manual(surname)
        count += 1

    print(f"\n(OK) Введено учеников: {count - 1}")
    print("Список учеников:")

    for index, surname in enumerate(game.get_players_list(), 1):
        print(f"  {index}. {surname}")


def show_rating(game):
    """Показывает текущий рейтинг."""
    if not game.has_players():
        print("\n(ВНИМАНИЕ) Нет учеников для отображения рейтинга.")
        return

    students = game.get_sorted_rating()

    print("\n" + "=" * 60)
    print("РЕЙТИНГ УЧЕНИКОВ (в порядке невозрастания)")
    print("=" * 60)

    for position, student in enumerate(students, 1):
        print(f"{position:2d}. {student.surname:20s} — рейтинг: {student.rating}")


def play_game(game):
    """Запускает игровой процесс."""
    if not game.has_players():
        print("\n(ВНИМАНИЕ) Сначала добавьте учеников (пункт 1 или 2).")
        return

    rounds = input_int("\nСколько раундов сыграть? ", min_val=1)

    print("\n" + "=" * 60)
    print("ПРОТОКОЛ ИГРЫ")
    print("=" * 60 + "\n")

    for round_num in range(1, rounds + 1):
        result = game.play_round(round_num)

        print(
            f"(Раунд {result['round']:3d}) "
            f"Старт: {result['start']:12s} | "
            f"Число: {result['number']:3d} | "
            f"{result['direction']:25s} | "
            f"Ход: {result['steps']:2d} шагов | "
            f"Доброе дело: {result['student']:12s} | "
            f"Рейтинг теперь: {result['rating']}"
        )

    print()
    show_rating(game)


def clear_players(game):
    """Очищает список учеников."""
    game.clear_players()
    print("\n(OK) Список учеников очищен.")


def main():
    """Главная функция программы."""
    show_welcome()

    game = Game()

    while True:
        show_menu()

        choice = input_int("Ваш выбор (1-6): ", min_val=1, max_val=6)

        if choice == 1:
            load_from_file(game)

        elif choice == 2:
            manual_input(game)

        elif choice == 3:
            play_game(game)

        elif choice == 4:
            show_rating(game)

        elif choice == 5:
            clear_players(game)

        elif choice == 6:
            print("\n" + "=" * 60)
            print("Спасибо за игру! До свидания!")
            print("=" * 60)
            break


if __name__ == "__main__":
    main()