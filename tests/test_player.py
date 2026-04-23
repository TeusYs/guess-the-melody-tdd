from game.player import Player


def test_player_has_name():
    player = Player("Игрок 1")
    assert player.name == "Игрок 1"
    
def test_player_starts_with_zero_score():
    player = Player("Игрок 1")
    assert player.score == 0