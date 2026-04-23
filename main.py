from game.player import Player
from game.melody import Melody
from game.game import GuessTheMelodyGame


def create_default_game():
    players = [
        Player("Игрок 1"),
        Player("Игрок 2"),
        Player("Игрок 3"),
    ]

    melodies = [
        Melody("Мелодия 1", "Король и Шут"),
        Melody("Мелодия 2", "Кино"),
        Melody("Мелодия 3", "Ария"),
        Melody("Мелодия 4", "Любэ"),
        Melody("Мелодия 5", "Наутилус Помпилиус"),
    ]

    return GuessTheMelodyGame(players, melodies)


def print_scores(game):
    print("\nТекущий счет:")
    for player in game.players:
        print(f"{player.name}: {player.score}")


def main():
    print("=== Игра 'Угадай мелодию' ===")
    game = create_default_game()

    while not game.is_over():
        current_player = game.current_player
        current_melody = game.current_melody

        print("\n--------------------------------")
        print(f"Ход игрока: {current_player.name}")
        print(f"Сейчас звучит: {current_melody.title}")

        answer = input("Введите ваш ответ: ")
        is_correct = game.guess(answer)

        if is_correct:
            print("Верно! +1 очко")
        else:
            print(f"Неверно. Правильный ответ: {current_melody.answer}")

        print_scores(game)

    print("\n=== Игра окончена ===")
    winners = game.get_winners()

    if len(winners) == 1:
        print(f"Победитель: {winners[0].name} ({winners[0].score} очков)")
    else:
        print("Ничья между игроками:")
        for winner in winners:
            print(f"- {winner.name} ({winner.score} очков)")


if __name__ == "__main__":
    main()