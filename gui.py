import tkinter as tk
from tkinter import messagebox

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


class GuessTheMelodyApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Угадай мелодию")
        self.root.geometry("500x400")
        self.root.resizable(False, False)

        self.game = create_default_game()

        self.title_label = tk.Label(
            root,
            text="Игра «Угадай мелодию»",
            font=("Arial", 18, "bold")
        )
        self.title_label.pack(pady=10)

        self.player_label = tk.Label(root, text="", font=("Arial", 14))
        self.player_label.pack(pady=5)

        self.melody_label = tk.Label(root, text="", font=("Arial", 14))
        self.melody_label.pack(pady=5)

        self.answer_entry = tk.Entry(root, font=("Arial", 14), width=30)
        self.answer_entry.pack(pady=10)

        self.submit_button = tk.Button(
            root,
            text="Ответить",
            font=("Arial", 12),
            command=self.submit_answer
        )
        self.submit_button.pack(pady=10)

        self.score_title = tk.Label(root, text="Счет:", font=("Arial", 14, "bold"))
        self.score_title.pack(pady=10)

        self.score_label = tk.Label(root, text="", font=("Arial", 12), justify="left")
        self.score_label.pack(pady=5)

        self.restart_button = tk.Button(
            root,
            text="Новая игра",
            font=("Arial", 12),
            command=self.restart_game,
            state=tk.DISABLED
        )
        self.restart_button.pack(pady=10)

        self.update_screen()

    def get_score_text(self):
        lines = []
        for player in self.game.players:
            lines.append(f"{player.name}: {player.score}")
        return "\n".join(lines)

    def update_screen(self):
        if self.game.is_over():
            self.player_label.config(text="Игра завершена")
            self.melody_label.config(text="Все мелодии закончились")
            self.answer_entry.config(state=tk.DISABLED)
            self.submit_button.config(state=tk.DISABLED)
            self.restart_button.config(state=tk.NORMAL)

            winners = self.game.get_winners()
            if len(winners) == 1:
                winner_text = f"Победитель: {winners[0].name} ({winners[0].score} очков)"
            else:
                names = ", ".join(
                    f"{winner.name} ({winner.score})" for winner in winners
                )
                winner_text = f"Ничья: {names}"

            messagebox.showinfo("Результат игры", winner_text)
            self.score_label.config(text=self.get_score_text())
            return

        self.player_label.config(text=f"Ход игрока: {self.game.current_player.name}")
        self.melody_label.config(text=f"Сейчас звучит: {self.game.current_melody.title}")
        self.score_label.config(text=self.get_score_text())

    def submit_answer(self):
        if self.game.is_over():
            return

        current_melody = self.game.current_melody
        answer = self.answer_entry.get()

        try:
            is_correct = self.game.guess(answer)
        except ValueError as error:
            messagebox.showerror("Ошибка", str(error))
            return

        if is_correct:
            messagebox.showinfo("Результат", "Верно! +1 очко")
        else:
            messagebox.showinfo(
                "Результат",
                f"Неверно.\nПравильный ответ: {current_melody.answer}"
            )

        self.answer_entry.delete(0, tk.END)
        self.update_screen()

    def restart_game(self):
        self.game = create_default_game()
        self.answer_entry.config(state=tk.NORMAL)
        self.submit_button.config(state=tk.NORMAL)
        self.restart_button.config(state=tk.DISABLED)
        self.answer_entry.delete(0, tk.END)
        self.update_screen()


def main():
    root = tk.Tk()
    app = GuessTheMelodyApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()