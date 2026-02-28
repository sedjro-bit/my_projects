import turtle


class Range:

    def __init__(self, value1, value2):
        self.__value1 = value1
        self.__value2 = value2

    def get_lower(self):
        return min(self.__value1, self.__value2)

    def get_upper(self):
        return max(self.__value1, self.__value2)

    def to_str(self):
        return f'[{self.get_lower()},{self.get_upper()}]'

    def size(self):
        return self.get_upper() - self.get_lower()

    def get_middle(self):
        return (self.get_upper() + self.get_lower()) / 2

    def get_union(self, other):
        lower = min(self.get_lower(), other.get_lower())
        upper = max(self.get_upper(), other.get_upper())
        return Range(lower, upper)

    def has_intersection(self, other):
        return (other.get_lower() <= self.get_lower() <= other.get_upper()) \
               or (other.get_lower() <= self.get_upper() <= other.get_upper())


class Point:

    def __init__(self, x, y):
        self.__x = x
        self.__y = y

    def get_x(self):
        return self.__x

    def get_y(self):
        return self.__y

    def to_str(self):
        return f'({self.get_x()},{self.get_y()})'

    def translation(self, dx, dy):
        self.__x += dx
        self.__y += dy

    def get_distance(self, other):
        a = (self.get_x() - other.get_x()) ** 2
        b = (self.get_y() - other.get_y()) ** 2
        return (a + b) ** (1/2)


class Segment:

    def __init__(self, point1, point2):
        self.__point1 = point1
        self.__point2 = point2

    def get_point1(self):
        return self.__point1

    def get_point2(self):
        return self.__point2

    def to_str(self):
        return f'[{self.get_point1().to_str()};{self.get_point2().to_str()}]'

    def translation(self, dx, dy):
        point1 = self.get_point1().translation(dx, dy)
        point2 = self.get_point2().translation(dx, dy) 
        
    def get_length(self):
        a = (self.get_point1().get_x() - self.get_point2().get_x()) ** 2
        b = (self.get_point1().get_y() - self.get_point2().get_y()) ** 2
        return (a + b) ** (1/2) 

    def get_projection_x(self):
        x1 = min(self.get_point1().get_x(),self.get_point2().get_x())
        x2 = max(self.get_point1().get_x(),self.get_point2().get_x())
        return Range(x1, x2)

    def get_projection_y(self):
        y1 = min(self.get_point1().get_y(),self.get_point2().get_y())
        y2 = max(self.get_point1().get_y(),self.get_point2().get_y())
        return Range(y1, y2)

    def get_middle(self):
        X = (self.get_point1().get_x() + self.get_point2().get_x()) / 2
        Y = (self.get_point1().get_y() + self.get_point2().get_y()) / 2
        return Point(X, Y)


class LSystem:
    def __init__(self, axiom: str, rules: dict):
        self._axiom = axiom
        self._rules = rules
        self._current_steps_count = 0
        self._current_word = axiom

    def reset(self):
        self._current_word = self._axiom
        self._current_steps_count = 0

    def get_current_word(self) -> str:
        return self._current_word

    def following_state(self):
        next_word = ""
        for char in self._current_word:
            next_word += self._rules.get(char, char)
        self._current_word = next_word
        self._current_steps_count += 1

    def generate(self, steps_count: int):
        self.reset()
        for _ in range(steps_count):
            self.following_state()
        return self._current_word
        

import turtle

class TurtleMemory:
    def __init__(self):
        self._turtle = turtle.Turtle()
        self._stack = [] 

    def draw_l_system(self, l_system, steps_count, starting_point, length, angle):
        instructions = l_system.generate(steps_count)
        
        self._turtle.penup()
        self._turtle.goto(starting_point.get_x(), starting_point.get_y())
        self._turtle.pendown()
        
        for char in instructions:
            if char == 'f':
                self._turtle.forward(length)
            elif char == '+':
                self._turtle.left(angle)
            elif char == '-':
                self._turtle.right(angle)
            elif char == '[':
                self._stack.append((self._turtle.position(), self._turtle.heading()))
            elif char == ']':
                pos, head = self._stack.pop()
                self._turtle.penup()
                self._turtle.goto(pos)
                self._turtle.setheading(head)
                self._turtle.pendown()


if __name__ == "__main__":
    range_test1, range_test2 = Range(18.2, 5), Range(10, 20)
    assert range_test1.to_str() == '[5,18.2]'
    assert range_test2.to_str() == '[10,20]'
    assert range_test1.size() == 13.2
    assert range_test2.size() == 10
    assert range_test1.get_middle() == 11.6
    assert range_test1.get_union(range_test2).to_str() == '[5,20]'
    assert range_test1.has_intersection(range_test2)

    point_test1, point_test2 = Point(1, 1), Point(-1, 1)
    assert point_test1.to_str() == '(1,1)'
    assert point_test2.to_str() == '(-1,1)'
    point_test1.translation(-1, 1)
    assert point_test1.get_distance(point_test2) == 2 ** 0.5

    segment_test = Segment(point_test1, point_test2)
    assert segment_test.to_str() == '[(0,2);(-1,1)]'
    segment_test.translation(2, 1)
    assert segment_test.to_str() == '[(2,3);(1,2)]'
    assert segment_test.get_length() == 2 ** 0.5
    assert segment_test.get_projection_x().to_str() == '[1,2]'
    assert segment_test.get_projection_y().to_str() == '[2,3]'
    assert segment_test.get_middle().to_str() == '(1.5,2.5)'

    AXIOM_TEST1 = 'fx'
    RULES_TEST1 = {'f': '', 'x': '-fx++fy-', 'y': '+fx--fy+'}
    AXIOM_TEST2 = 'f--f--f'
    RULES_TEST2 = {'f': 'f+f--f+f'}
    AXIOM_TEST3 = 'x'
    RULES_TEST3 = {'x': 'f[+x]f[-x]+x', 'f': 'ff'}

    l_system_test = LSystem(AXIOM_TEST1, RULES_TEST1)
    print(l_system_test.generate(3))
    assert l_system_test.generate(3) == '---fx++fy-+++fx--fy+-+++-fx++fy---+fx--fy++-'
    l_system_test = LSystem(AXIOM_TEST2, RULES_TEST2)
    assert l_system_test.generate(1) == 'f+f--f+f--f+f--f+f--f+f--f+f'
    TurtleMemory().draw_l_system(l_system_test, 3, Point(-350,200), 26, 60)
    l_system_test = LSystem(AXIOM_TEST3, RULES_TEST3)
    assert l_system_test.generate(2) == 'ff[+f[+x]f[-x]+x]ff[-f[+x]f[-x]+x]+f[+x]f[-x]+x'
    print("Tests all OK")
    TurtleMemory().draw_l_system(l_system_test, 5, Point(-50, 0), 8, 5)
    turtle.bye()
