from tkinter import *
from tkinter import messagebox
from Grid_Manager import Grid


class TicTacToe:
    def __init__(self, master):
        self.master = master
        self.master.title("Tic Tac Toe - POO")

        # Initialisation de la donnée
        self.game_grid = Grid([[0, 0, 0], [0, 0, 0], [0, 0, 0]])
        self.current_player = "X"
        self.symbols = {"X": 1, "O": 2}  # Mapping symbole -> valeur numérique

        self.buttons = []
        self.create_widgets()

    def create_widgets(self):
        """Crée l'interface graphique."""
        for r in range(3):
            row_btns = []
            for c in range(3):
                btn = Button(self.master, bg="black", fg="white", text="", font=('Arial', 20, 'bold'),
                             width=4, height=2,
                             command=lambda row=r, col=c: self.au_clic(row, col))
                btn.grid(row=r, column=c, padx=5, pady=5)
                row_btns.append(btn)
            self.buttons.append(row_btns)
        self.quit_button = Button(self.master, text="Quitter", command=self.master.destroy, bg="red", fg="black")
        self.quit_button.grid(row=3, column=1)

    def au_clic(self, r, c):
        # On récupère le bouton cliqué via notre liste 2D
        btn = self.buttons[r][c]

        # Vérification : la case est-elle vide ?
        cell_number = self.game_grid.get_cell_number_from_coordinates(r, c)
        if self.game_grid.get_cell(cell_number) == 0:
            # 1. Mise à jour Data
            val = self.symbols[self.current_player]
            self.game_grid.set_cell(cell_number, val)

            # 2. Mise à jour Visuelle
            color = "blue" if self.current_player == "X" else "red"
            btn.config(text=self.current_player, fg=color)

            # 3. Vérification de fin de partie
            if self.is_won(val):
                messagebox.showinfo("Bravo", f"Le joueur {self.current_player} a gagné !")
                self.reset_game()
            elif self.is_null():
                messagebox.showinfo("Nul", "Match nul !")
                self.reset_game()
            else:
                # 4. Changement de joueur
                self.current_player = "O" if self.current_player == "X" else "X"

    def is_won(self, value):

        for i in range(self.game_grid.get_lines_count()):
            line = self.game_grid.get_line(i)
            if line.count(value) == 3:
                return True

        for j in range(self.game_grid.get_columns_count()):
            column = self.game_grid.get_column(j)
            if column.count(value) == 3:
                return True

        if (self.game_grid.get_diagonal().count(value) == 3
                or self.game_grid.get_anti_diagonal().count(value) == 3):
            return True
        return False

    def is_null(self):
        return True if self.game_grid.get_count(0) == 0 else False

    def reset_game(self):
        """Réinitialise le jeu pour une nouvelle partie."""
        self.game_grid = Grid([[0, 0, 0], [0, 0, 0], [0, 0, 0]])
        self.current_player = "X"
        for row in self.buttons:
            for btn in row:
                btn.config(text="", fg="black")


# --- Lancement du programme ---
if __name__ == "__main__":
    root = Tk()
    jeu = TicTacToe(root)
    root.mainloop()