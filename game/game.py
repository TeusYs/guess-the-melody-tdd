class GuessTheMelodyGame:
    def __init__(self, players, melodies):
        if len(players) != 3:
            raise ValueError("В игре должно быть ровно 3 игрока")
        self.players = players
        self.melodies = melodies