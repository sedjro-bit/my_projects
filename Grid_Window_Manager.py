import tkinter as tk

class MyApp(tk.Tk):

    __COLORS = {"c": "white", "cell_foreground": "white",
                "grid_lines": "black", "grid_text": "dark blue", "widget_text": "orange"}

    def __init__(self, grid, cell_size=50, gutter_size=0, margin_size=10):

        tk.Tk.__init__(self)

        self.title("Mon application d’affichage d’une grille")

        self.__grid = grid
        self.__cell_size = cell_size
        self.__gutter = gutter_size
        self.__margin = margin_size

        c_width = (grid.get_columns_count() * self.__cell_size) + ((grid.get_columns_count() - 1) * self.__gutter) + (2 * self.__margin)
        c_height = (grid.get_lines_count() * self.__cell_size) + ((grid.get_lines_count() - 1) * self.__gutter) + (2 * self.__margin)

        self.__f_main = tk.Frame(self)
        self.__f_main.pack()

        self.__c_draw = tk.Canvas(
            self.__f_main, 
            width=c_width, 
            height=c_height, 
            bg=self.__COLORS["c"]
        )
        self.__c_draw.pack()

        self.__b_quit = tk.Button(
            self, 
            text="Quitter", 
            command=self.destroy,
            fg="black",
            bg='red'
        )
        self.__b_quit.pack(side="right")

        # Appel de la méthode de dessin
        self.draw_grid(grid_lines=True, content=True)

    def draw_grid(self, grid_lines=True, content=True):

        self.__c_draw.delete("all")
        
        # Taille du texte : un tier de la taille de la case
        font_size = self.__cell_size // 3

        for r in range(self.__grid.get_lines_count()):
            for c in range(self.__grid.get_columns_count()):
                # Calcul des coordonnées x et y du coin haut-gauche
                x1 = self.__margin + c * (self.__cell_size + self.__gutter)
                y1 = self.__margin + r * (self.__cell_size + self.__gutter)
                
                # Coordonnées du coin bas-droit
                x2 = x1 + self.__cell_size
                y2 = y1 + self.__cell_size

                # Récupération de la valeur
                val = self.__grid.get_cell(self.__grid.get_cell_number_from_coordinates(r, c))
                
                # Choix de la couleur de fond
                color_fill = self.__COLORS["cell_foreground"] if val else self.__COLORS["cell_foreground"]
                color_outline = self.__COLORS["grid_lines"] if grid_lines else ""

                # Dessin de la case
                self.__c_draw.create_rectangle(
                    x1, y1, x2, y2, 
                    fill=color_fill, 
                    outline=color_outline
                )

                # Dessin du texte au centre de la case
                if content and val is not None:
                    self.__c_draw.create_text(
                        (x1 + x2) / 2, 
                        (y1 + y2) / 2,
                        text=str(val),
                        fill=self.__COLORS["grid_text"],
                        font=("Arial", font_size, "bold")
                    )

# --- Bloc de test ---
if __name__ == "__main__":
    # Simulation d'une classe Grid pour l'exemple
    from Planet_Representation import PlanetAlpha
    LINES_COUNT = 10
    COLUMNS_COUNT = 10
    mon_quadrillage = PlanetAlpha("Rama", COLUMNS_COUNT, LINES_COUNT, "-")

    habitant = "a"
    for i in range(LINES_COUNT * COLUMNS_COUNT):
        if mon_quadrillage.get_random_free_place() != -1:
            mon_quadrillage.born(mon_quadrillage.get_random_free_place(), habitant+str(i))
        else:
            break
    app = MyApp(mon_quadrillage, 40, 2, 10)
    app.mainloop()

