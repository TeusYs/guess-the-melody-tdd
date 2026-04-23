import pytest
from game.game import GuessTheMelodyGame
from game.player import Player
from game.melody import Melody

def test_game_accepts_three_players():
    players = [Player("Игрок 1"), Player("Игрок 2"), Player("Игрок 3")]
    game = GuessTheMelodyGame(players, ["melody"])
    assert len(game.players) == 3


def test_game_requires_exactly_three_players():
    players = [Player("Игрок 1"), Player("Игрок 2")]
    with pytest.raises(ValueError):
        GuessTheMelodyGame(players, ["melody"])


def test_game_requires_at_least_one_melody():
    players = [Player("Игрок 1"), Player("Игрок 2"), Player("Игрок 3")]
    with pytest.raises(ValueError):
        GuessTheMelodyGame(players, [])

def test_current_player_is_first_player_initially():
    players = [Player("Игрок 1"), Player("Игрок 2"), Player("Игрок 3")]
    melodies = [Melody("Песня 1", "Ответ 1")]
    game = GuessTheMelodyGame(players, melodies)

    assert game.current_player.name == "Игрок 1"

def test_turn_moves_to_next_player():
    players = [Player("Игрок 1"), Player("Игрок 2"), Player("Игрок 3")]
    melodies = [Melody("Песня 1", "Ответ 1")]
    game = GuessTheMelodyGame(players, melodies)

    game.next_turn()

    assert game.current_player.name == "Игрок 2"

def test_turn_cycles_back_to_first_player():
    players = [Player("Игрок 1"), Player("Игрок 2"), Player("Игрок 3")]
    melodies = [Melody("Песня 1", "Ответ 1")]
    game = GuessTheMelodyGame(players, melodies)

    game.next_turn()
    game.next_turn()
    game.next_turn()

    assert game.current_player.name == "Игрок 1"

def test_game_returns_current_melody():
    players = [Player("Игрок 1"), Player("Игрок 2"), Player("Игрок 3")]
    melodies = [Melody("Песня 1", "Король и Шут")]
    game = GuessTheMelodyGame(players, melodies)

    assert game.current_melody.title == "Песня 1"

def test_correct_answer_adds_point_to_current_player():
    players = [Player("Игрок 1"), Player("Игрок 2"), Player("Игрок 3")]
    melodies = [Melody("Песня 1", "Король и Шут")]
    game = GuessTheMelodyGame(players, melodies)

    result = game.guess("Король и Шут")

    assert result is True
    assert players[0].score == 1

def test_wrong_answer_does_not_add_point():
    players = [Player("Игрок 1"), Player("Игрок 2"), Player("Игрок 3")]
    melodies = [Melody("Песня 1", "Король и Шут")]
    game = GuessTheMelodyGame(players, melodies)

    result = game.guess("Неверный ответ")

    assert result is False
    assert game.current_player.score == 0

def test_answer_comparison_ignores_case_and_spaces():
    players = [Player("Игрок 1"), Player("Игрок 2"), Player("Игрок 3")]
    melodies = [Melody("Песня 1", "Король и Шут")]
    game = GuessTheMelodyGame(players, melodies)

    result = game.guess("  король и шут ")

    assert result is True
    assert players[0].score == 1

def test_game_moves_to_next_melody_after_guess():
    players = [Player("Игрок 1"), Player("Игрок 2"), Player("Игрок 3")]
    melodies = [
        Melody("Песня 1", "Ответ 1"),
        Melody("Песня 2", "Ответ 2"),
    ]
    game = GuessTheMelodyGame(players, melodies)

    game.guess("Ответ 1")

    assert game.current_melody.title == "Песня 2"

def test_turn_moves_to_next_player_after_guess():
    players = [Player("Игрок 1"), Player("Игрок 2"), Player("Игрок 3")]
    melodies = [
        Melody("Песня 1", "Ответ 1"),
        Melody("Песня 2", "Ответ 2"),
    ]
    game = GuessTheMelodyGame(players, melodies)

    game.guess("Ответ 1")

    assert game.current_player.name == "Игрок 2"

def test_game_is_over_when_all_melodies_are_used():
    players = [Player("Игрок 1"), Player("Игрок 2"), Player("Игрок 3")]
    melodies = [Melody("Песня 1", "Ответ 1")]
    game = GuessTheMelodyGame(players, melodies)

    game.guess("Ответ 1")

    assert game.is_over() is True

def test_current_melody_is_none_when_game_is_over():
    players = [Player("Игрок 1"), Player("Игрок 2"), Player("Игрок 3")]
    melodies = [Melody("Песня 1", "Ответ 1")]
    game = GuessTheMelodyGame(players, melodies)

    game.guess("Ответ 1")

    assert game.current_melody is None

def test_game_returns_winners():
    players = [Player("Игрок 1"), Player("Игрок 2"), Player("Игрок 3")]
    melodies = [
        Melody("Песня 1", "Ответ 1"),
        Melody("Песня 2", "Ответ 2"),
        Melody("Песня 3", "Ответ 3"),
    ]
    game = GuessTheMelodyGame(players, melodies)

    game.guess("Ответ 1")
    game.guess("мимо")
    game.guess("Ответ 3")

    winners = game.get_winners()

    assert len(winners) == 2
    assert winners[0].name == "Игрок 1"
    assert winners[1].name == "Игрок 3"