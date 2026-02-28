from Elements import *
from Planet_Representation import PlanetAlpha
import tkinter as tk

class Main(tk.Tk):
    __COLORS = {'cell background': 'white', 'cell foreground': 'red', 'grid_lines': 'black', 'grid_text': 'dark blue', 'widget_text': 'orange'}
    __FONTS = {'basic': ('arial', 16, 'bold')}
    __AUTHORIZED_TYPES = {Ground, Water, Herb, Cow, Lion, Dragon}

    def __init__(self, planet_name, latitude_cells_count, longitude_cells_count, cell_size=50, gutter_size=0, margin_size=10):
        tk.Tk.__init__(self)
        self.title("Mon application d'affichage d'une planète") # [cite: 1778]

        # Initialisation des attributs privés [cite: 1897-1900]
        self.__planet_alpha = PlanetAlpha(planet_name, latitude_cells_count, longitude_cells_count, ground=' ')
        self.__cell_size = cell_size
        self.__gutter_size = gutter_size
        self.__margin_size = margin_size

        # Calcul des dimensions du Canvas [cite: 1777]
        c_width = (longitude_cells_count * self.__cell_size) + ((longitude_cells_count - 1) * self.__gutter_size) + (2 * self.__margin_size)
        c_height = (latitude_cells_count * self.__cell_size) + ((latitude_cells_count - 1) * self.__gutter_size) + (2 * self.__margin_size)

        # Structure de l'interface [cite: 1888, 1889, 1901-1907]
        self.__f_main = tk.Frame(self)
        self.__f_main.pack(side='left')

        self.__c_draw = tk.Canvas(self.__f_main, width=c_width, height=c_height, bg='lightgrey')
        self.__c_draw.pack()

        self.__f_info = tk.Frame(self)
        self.__f_info.pack(side='right', fill='x', expand=True)

        self.__l_elements = tk.Label(self.__f_info,bg='lavender', text="Informations", font=self.__FONTS['basic'], fg=self.__COLORS['grid_text'])
        self.__l_elements.pack(side='top', fill='x')

        self.__lb_elements = tk.Listbox(self.__f_info, font=self.__FONTS['basic'])
        self.__lb_elements.pack(side='top', fill='both', expand=True)

        self.__f_manager = tk.Frame(self.__f_info)
        self.__f_manager.pack(side='bottom')

        self.__b_quit = tk.Button(self.__f_manager, text="Quitter", command=self.destroy, fg=self.__COLORS['widget_text'])
        self.__b_quit.pack()

        self.draw_planet(grid_lines=True, content=True)

    def get_planet(self):
        return self.__planet_alpha
    
    def add_element(self, cell_number, element):
        # On vérifie si le type est autorisé [cite: 1862, 1896]
        if element in self.__AUTHORIZED_TYPES:
            self.__planet_alpha.born(cell_number, element())
    
    def add_element_randomly(self, element):
        place = self.__planet_alpha.get_random_free_place()
        if place != -1:
            self.add_element(place, element)
    
    def populate(self, types_count):
        for element_type, count in types_count.items():
            while count > 0:
                self.add_element_randomly(element_type)
                count -= 1

    def get_types_cell_numbers(self):
        # Retourne un dictionnaire {Classe: nombre} [cite: 1890, 1912]
        stats = {}
        for typ in self.__AUTHORIZED_TYPES:
            # On compte les occurrences du caractère de l'élément sur la planète
            count = len(self.__planet_alpha.get_same_value_cell_numbers(typ()))
            stats[typ()] = count
        return stats
    
    def __repr__(self):
        stats = self.get_types_cell_numbers()
        res = ''
        for k, v in stats.items():
            if k != Ground():
                res += f"{v} {k.__class__.__name__}s ({k})\n"
        return res
    
    def __str__(self):
        all_cells = self.__planet_alpha.get_lines_count() * self.__planet_alpha.get_columns_count()
        occupied = sum(v for k, v in self.get_types_cell_numbers().items() if k != Ground)
        
        res = f"{self.__planet_alpha.get_name()}\n"
        res += f"{occupied} / {all_cells} inhabitants\n"
        return res

    def draw_planet(self, grid_lines=True, content=True):
        self.__c_draw.delete("all")
        stats_text = self.__repr__()
        
        # Mise à jour des labels d'info
        self.__l_elements.config(text=str(self))
        self.__lb_elements.delete(0, tk.END)
        for line in stats_text.split('\n'):
            if line: self.__lb_elements.insert(tk.END, line)

        # Dessin de la grille [cite: 1779, 1780, 1914]
        for cel in range(self.__planet_alpha.get_lines_count() * self.__planet_alpha.get_columns_count()):
            r, c = self.__planet_alpha.get_coordinates_from_cell_number(cel)
            
            x1 = self.__margin_size + c * (self.__cell_size + self.__gutter_size)
            y1 = self.__margin_size + r * (self.__cell_size + self.__gutter_size)
            x2 = x1 + self.__cell_size
            y2 = y1 + self.__cell_size

            val_char = self.__planet_alpha.get_cell(cel)
            
            # Couleur : blanc si vide (Ground), sinon background par défaut [cite: 1781]
            color_fill = self.__COLORS["cell background"]
            color_outline = self.__COLORS["grid_lines"] if grid_lines else ""

            self.__c_draw.create_rectangle(x1, y1, x2, y2, fill=color_fill, outline=color_outline)

            if content and val_char != self.__planet_alpha.get_ground():
                self.__c_draw.create_text(
                    (x1 + x2) / 2, (y1 + y2) / 2,
                    text=val_char,
                    fill=self.__COLORS["grid_text"],
                    font=self.__FONTS['basic']
                )

if __name__ == '__main__':
    app = Main("Terre", 20, 30, cell_size=30, gutter_size=5, margin_size=10)
    app.populate({Lion: 70, Cow: 30})
    app.populate({Water: 100, Herb: 1000})
    
    nw = app.get_planet().get_cell_neighborhood_numbers(0, PlanetAlpha.WIND_ROSE)
    app.get_planet().die(0)
    for cell in nw:
        app.get_planet().die(cell)
    
    print(app.get_planet().get_grid_str(" "))
    app.draw_planet(False)
    app.mainloop()