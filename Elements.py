import random as rd

class Element:
    
    def __init__(self, char_repr):
        self.__char_repr = char_repr

    def __str__(self):
        return self.__char_repr
        
    def __repr__(self):
        return self.__char_repr
    
    def __eq__(self, other):
        return repr(self) == repr(other) or type(self) == type(other)
    
    def __hash__(self):
        return hash(self.__char_repr)
    
class Ground(Element):
    
    def __init__(self):
        Element.__init__(self, char_repr='\u2B1C')
    
class Resource(Element):

    def __init__(self, char_repr, value):
        Element.__init__(self, char_repr)
        self.__value = value
    
    def get_value(self):
        return self.__value
    
class Water(Resource):

    def __init__(self):
        Resource.__init__(self, char_repr='\U0001F41F', value=1)

class Herb(Resource):

    def __init__(self):
        Resource.__init__(self, char_repr='\U0001F33F', value=0)

class Animal(Element):

    def __init__(self, char_repr, life_max):
        Element.__init__(self, char_repr)
        self.__life_max = life_max
        self.__age = 0
        self.__gender = rd.choice([0,1])
        self.__bar_life = [life_max, life_max]
        self.__current_direction = [0, 0]
        while self.__current_direction == [0, 0]:
            self.__current_direction = [rd.choice([-1,0,1]), rd.choice([-1,0,1])]
        
    def get_age(self):
        return self.__age
    
    def ageing(self, year):
        self.__age += year

    def get_gender(self):
        return self.__gender
    
    def get_life_max(self):
        return self.__bar_life[1]
    
    def get_life(self):
        return self.__bar_life[0]
    
    def is_alive(self):
        return self.get_life() > 0
    
    def is_dead(self):
        return 0 if self.is_alive() else 1
    
    def recovering_life(self, value):
        self.__bar_life[0] += value
        if self.__bar_life[0] > self.__bar_life[1]:
            self.__bar_life[0] = self.__bar_life[1]

    def losing_life(self, value):
        self.__bar_life[0] -= value
        if self.__bar_life[0] < 0:
            self.__bar_life[0] = 0
    
    def get_current_direction(self):
        return self.__current_direction
    
    def set_current_direction(self, line_direction, column_direction):
        self.__current_direction = [line_direction, column_direction]

class Cow(Animal):

    def __init__(self):
        Animal.__init__(self, char_repr='\U0001F42E', life_max=2)

class Dragon(Animal):

    def __init__(self):
        Animal.__init__(self, char_repr='\U0001F432', life_max=2)

class Lion(Animal):

    def __init__(self):
        Animal.__init__(self, char_repr='\U0001F981', life_max=2)

class Mouse(Animal):

    def __init__(self):
        Animal.__init__(self, char_repr='\U0001F42D', life_max=2)

if __name__ == '__main__':
    a = Element('ab')
    b = Element('ba')
    print(a == b)
    g = Ground()
    w = Water()
    h = Herb()
    print(g, w, h)

    habitants = [Cow(), Dragon(), Lion(), Mouse()]
    for hab in habitants:
        print(hab)
        print(hab.get_age())
        print(hab.get_gender())
        print(hab.get_life_max())
        print(hab.get_life())
        print(hab.is_alive())
        print(hab.is_dead())
        print(hab.get_current_direction())
        hab.ageing(12)
        print(hab.get_age())
        hab.losing_life(5)
        print(hab.get_life())
        hab.set_current_direction(8,9)
        print(hab.get_current_direction())
        print('\n\n')