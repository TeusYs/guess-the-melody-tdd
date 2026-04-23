class GuessTheMelodyGame:
    def __init__(self, players, melodies):
        if len(players) != 3:
            raise ValueError("В игре должно быть ровно 3 игрока")
        if len(melodies) == 0:
            raise ValueError("Список мелодий не должен быть пустым")

        self.players = players
        self.melodies = melodies
        self.current_player_index = 0
        self.current_melody_index = 0

    @property
    def current_player(self):
        return self.players[self.current_player_index]

    @property
    def current_melody(self):
        if self.is_over():
            return None
        return self.melodies[self.current_melody_index]

    def next_turn(self):
        self.current_player_index = (self.current_player_index + 1) % len(self.players)

    def guess(self, answer):
        if self.is_over():
            raise ValueError("Игра уже завершена")

        normalized_user_answer = answer.strip().lower()
        normalized_correct_answer = self.current_melody.answer.strip().lower()

        is_correct = normalized_user_answer == normalized_correct_answer
        if is_correct:
            self.current_player.add_point()

        self.current_melody_index += 1
        self.next_turn()
        return is_correct

    def is_over(self):
        return self.current_melody_index >= len(self.melodies)

    def get_winners(self):
        max_score = max(player.score for player in self.players)
        return [player for player in self.players if player.score == max_score]