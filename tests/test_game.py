import pytest
from game.game import GuessTheMelodyGame
from game.player import Player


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