from Grid_Manager import Grid
import random

class PlanetAlpha(Grid):

    NORTH, EAST, SOUTH, WEST = (-1, 0), (0, 1), (1, 0), (0, -1)
    NORTH_EAST, SOUTH_EAST, SOUTH_WEST, NORTH_WEST = (-1, 1), (1, 1), (1, -1), (-1, -1)
    CARDINAL_POINTS = (NORTH, EAST, SOUTH, WEST)
    WIND_ROSE = (NORTH, NORTH_EAST, EAST, SOUTH_EAST, SOUTH, SOUTH_WEST, WEST, NORTH_WEST)

    def __init__(self, name, latitude_cells_count, longitude_cells_count, ground):
        grid_init = [[ground for _ in range(longitude_cells_count)]
                     for _ in range(latitude_cells_count)]
        Grid.__init__(self, grid_init)
        self.__name = name
        self.__ground = ground

    def get_name(self):
        return self.__name

    def get_ground(self):
        return self.__ground

    def get_random_free_place(self):
        all_free_cells = self.get_same_value_cell_numbers(self.__ground)
        return random.choice(all_free_cells) if all_free_cells else -1

    def born(self, cell_number, element):
        if self.get_cell(cell_number) == self.__ground:
            self.set_cell(cell_number, element)
            return 1
        return 0

    def die(self, cell_number):
        if self.get_cell(cell_number) != self.__ground:
            self.set_cell(cell_number, self.__ground)
            return 1
        return 0

    def __repr__(self):
        habitants = self.get_lines_count() * self.get_columns_count() - self.get_count(self.__ground)
        return f"{self.__name} : {habitants} habitants\n {self.get_grid_str('')}"
        
        
    

if __name__ == "__main__":
    p = PlanetAlpha("Terre", 10, 15, '.')
    print(p.get_grid_str(''))
    print('\n\n')
    p.born(10, 'a')
    print(p.get_grid_str(''))
    print('\n\n')
    p.die(10)
    print(p.get_grid_str(''))
    print('\n\n')
    p.born(6, 'a')
    p.born(25,'b')
    print(p)
    
