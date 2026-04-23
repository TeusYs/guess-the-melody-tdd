class GuessTheMelodyGame:
    def __init__(self, players, melodies):
        if len(players) != 3:
            raise ValueError("В игре должно быть ровно 3 игрока")
        if len(melodies) == 0:
            raise ValueError("Список мелодий не должен быть пустым")

        self.players = players
        self.melodies = melodies