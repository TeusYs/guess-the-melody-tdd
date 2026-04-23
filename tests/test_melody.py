from game.melody import Melody


def test_melody_has_title_and_answer():
    melody = Melody("Песня 1", "Король и Шут")
    assert melody.title == "Песня 1"
    assert melody.answer == "Король и Шут"