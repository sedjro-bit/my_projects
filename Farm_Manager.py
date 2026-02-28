import random

class Human:

    __humans_count = 0
    __nationalities_greetings = {'fr': 'Bonjour', 'en': 'Hello', 'pl': 'Dzień dobry'}

    @classmethod
    def get_humans_count(cls):
        return cls.__humans_count

    @classmethod
    def add_nationality_greetings(cls, nationality, greetings):
        cls.__nationalities_greetings[nationality] = greetings if nationality not in cls.__nationalities_greetings else None

    def __init__(self, first_names, last_name, alpha_code2, majority=18):
        """ Constructeur de la classe Human
        - attribut 'full_name' initialisé en concaténant les éléments de 'first_names' au nom de famille 'last_name'
        - attribut 'nationality' initialisé avec le code de la nationalité 'alpha_code2'
        - attribut 'greetings' initialisé avec l'attribut de classe '__nationalities_greetings'
        - attribut 'age' initialisé à la valeur 0
        - attribut 'majority' initialisé avec 'majority"
        """
        self.__full_name = ' '.join(first_names + [last_name])
        self.__nationality = alpha_code2
        self.__age = 0
        self.__majority = majority

    def get_full_name(self):
        return self.__full_name

    def get_nationality(self):
        return self.__nationality

    def get_greetings(self):
        return self.__nationalities_greetings[self.get_nationality()]

    def get_age(self):
        return self.__age

    def get_majority(self):
        return self.__majority

    def is_adult(self):
        """
        Retourne 'True' si la majorité est atteinte. 'False' sinon.
        """
        return True if self.get_age() >= self.get_majority() else False

    def get_info(self):
        """
        Retourne la chaine de caractère indiquant toutes les informations
        """
        if self.is_adult():
            return f"Identité : {self.get_full_name()} - Nationalité : {self.get_nationality().upper()} - \
Age : {self.get_age()} ans (majeur)"
        else:
            return f"Identité : {self.get_full_name()} - Nationalité : {self.get_nationality().upper()} - \
Age : {self.get_age()} ans (mineur)"

    def ageing(self, years=1):
        """
        ajoute les années 'years' à l'age
        """
        self.__age += years

    def get_shout(self):
        """
        Retourne la chaine de caractère selon l'âge:
        - jusqu'à an : "Ouin ouin"
        - jusqu'à 2 ans : "Areuh baba gaga"
        - jusqu'à 3 ans : les salutations en mélangeant les lettres
        - à partir de 3 ans : les salutations normales
        """
        if self.__age < 1:
            return "Ouin ouin"
        elif 1 <= self.__age < 2:
            return "Areuh baba gaga"
        elif 2 <= self.__age < 3:
            word = [i for i in self.get_greetings()]
            random.shuffle(word)
            return ''.join(word)
        else:
            return self.get_greetings()
        
class French(Human):

    def __init__(self, first_names, last_name):
        Human.__init__(self, first_names, last_name, 'fr', majority=18)
    
    def get_shout(self):
        return f"Je m'appelle {self.get_full_name()} et j'ai la nationalité française. {self.get_greetings()} !"

class Polish(Human):

    def __init__(self, first_names, last_name):
        Human.__init__(self, first_names, last_name, 'pl', majority=18)
    
    def get_shout(self):
        return f"Je m'appelle {self.get_full_name()} et j'ai la nationalité polonaise. {self.get_greetings()} !"

class English(Human):

    def __init__(self, first_names, last_name):
        Human.__init__(self, first_names, last_name, 'en', majority=18)
    
    def get_shout(self):
        return f"Je m'appelle {self.get_full_name()} et j'ai la nationalité anglaise. {self.get_greetings()} !"

class Animal:

    def __init__(self, nickname, owner=None):
        self.__nickname = nickname
        self.__owner = owner

    def get_nickname(self):
        return self.__nickname
    
    def set_nickname(self, nickname):
        self.__nickname = nickname

    def get_owner(self):
        return self.__owner
    
    def take_owner(self, owner):
        self.__owner = owner

class Cow(Animal):

    def __init__(self, nickname, weight, owner):
        """Constructor de la classe Cow
        - attribut 'nickname" initialisé par la chaine de caractère du paramètre 'nickname'
        - attribut 'weight' initialisé par le réel du paramètre 'weight"
        - attribut 'owner' initialisé par un objet Human du paramètre 'owner'
        """
        Animal.__init__(self, nickname, owner)
        self.__weight = weight

    def get_weight(self):
        return self.__weight

    def get_info(self):
        """ Retourne la chaine de caractère indiquant toutes les informations """
        return f"{self.get_nickname()} : cow de {self.get_weight()} Kg. Appartient à {self.get_owner().get_full_name()}."

    def gain_weight(self, weight=1.):
        """ ajoute le réel 'weight' au poids """
        self.__weight += weight

    def lose_weight(self, weight=1.):
        """ retire le réel 'weight' au poids """
        self.__weight -= weight

    @staticmethod
    def get_shout():
        """ Retourne la chaine de caractère 'Meuh'"""
        return 'Meuh'


class Dog(Animal):

    def __init__(self, nickname, owner=None, state=0):
        """Constructor de la classe Dog
        - attribut 'nickname" initialisé par la chaine de caractère du paramètre 'nickname'
        - attribut 'owner' initialisé par un objet Human ou None du paramètre 'owner'
        - attribut 'state' initialisé par la valeur 0 ou 1 du paramètre 'state'"
        """
        Animal.__init__(self, nickname, owner)
        self.__state = state

    def get_state(self):
        return self.__state

    def get_info(self):
        """ Retourne la chaine de caractère indiquant toutes les informations """
        info = f"{self.get_nickname()} : dog "
        if self.get_state() == 0:
            info += 'cool.'
        else:
            info += 'en colère.'
        if self.get_owner() is None:
            info += " N'a pas de propriétaire."
        else:
            info += f" Appartient à {self.get_owner().get_full_name()}."
        return info

    def swap_state(self):
        """ inverse l'état"""
        self.__state = not(self.__state)

    def get_shout(self):
        """ Retourne la chaine de caractère 'Ouah ouah' ou 'Grrr' selon l'état"""
        return 'Ouah ouah' if self.get_state() == 0 else 'Grrr'

class Cat(Animal):

    def __init__(self, nickname, owner=None):
        Animal.__init__(self, nickname, owner)
    
    def get_shout(self):
        return 'Ronron' if self.get_owner() else 'Miaou'
    
class Chicken(Animal):
    
    def __init__(self, nickname, owner=None, sex=[0,1]):
        Animal.__init__(self, nickname, owner)
        self.__sex = random.choice(sex)
    
    def get_sex(self):
        return self.__sex
    
    def get_info(self):
        info = f"{self.get_nickname()} appartient à {self.get_owner().get_full_name()}. C'est "
        genre = 'une poule.' if self.__sex == 0 else 'un coq.'
        return info + genre
    
    def get_shout(self):
        return 'Cocorico' if self.__sex == 1 else 'cot cot cot'

class Farm:

    def __init__(self, name, owner):
        self.__name = name
        self.__owner = owner
        self.__inhabitants = {owner}
        
    def populate(self, inhabitant):
        self.__inhabitants.add(inhabitant)

    def get_talk(self):
        return self.__owner.get_greetings() if self.__owner.get_greetings() else self.get_shout()

    def get_population(self):
        print(self.__name, '\n')
        for person in self.__inhabitants:
            print(person.get_shout())

if __name__ == "__main__":
    random.seed(100)
    farmer = Human(["Marcel", "Robert"], "Duchamps", "fr", 18)
    farmer.ageing(35)
    assert farmer.get_info() == 'Identité : Marcel Robert Duchamps - Nationalité : FR - Age : 35 ans (majeur)'
    assert farmer.get_shout() == 'Bonjour'
    farmeress = Human(["Marcela"], "Zpola", "pl", 18)
    farmeress.ageing(36)
    assert farmeress.get_info() == 'Identité : Marcela Zpola - Nationalité : PL - Age : 36 ans (majeur)'
    assert farmeress.get_shout() == 'Dzień dobry'
    boy = Human(["Marcel",  "junior"], "Duchamps Zpola", "fr")
    assert boy.get_info() == 'Identité : Marcel junior Duchamps Zpola - Nationalité : FR - Age : 0 ans (mineur)'
    assert boy.get_shout() == 'Ouin ouin'
    boy.ageing()
    assert boy.get_info() == 'Identité : Marcel junior Duchamps Zpola - Nationalité : FR - Age : 1 ans (mineur)'
    assert boy.get_shout() == 'Areuh baba gaga'
    boy.ageing()
    assert boy.get_info() == 'Identité : Marcel junior Duchamps Zpola - Nationalité : FR - Age : 2 ans (mineur)'
    assert boy.get_shout() == 'Bonrujo'
    boy.ageing()
    assert boy.get_info() == 'Identité : Marcel junior Duchamps Zpola - Nationalité : FR - Age : 3 ans (mineur)'
    assert boy.get_shout() == 'Bonjour'
    milk_cow = Cow("Aglaë", 300, farmer)
    milk_cow.gain_weight(30)
    milk_cow.lose_weight(20)
    assert milk_cow.get_info() == 'Aglaë : cow de 310 Kg. Appartient à Marcel Robert Duchamps.'
    milk_cow.take_owner(farmeress)
    assert milk_cow.get_info() == 'Aglaë : cow de 310 Kg. Appartient à Marcela Zpola.'
    assert milk_cow.get_shout() == 'Meuh'
    stray_dog = Dog("Médor", state=0)
    assert stray_dog.get_info() == "Médor : dog cool. N'a pas de propriétaire."
    assert stray_dog.get_shout() == 'Ouah ouah'
    stray_dog.take_owner(boy)
    stray_dog.swap_state()
    assert stray_dog.get_info() == "Médor : dog en colère. Appartient à Marcel junior Duchamps Zpola."
    assert stray_dog.get_shout() == 'Grrr'
    print("Tests all OK")
    farm = Farm("Fermarcel", farmer)
    farm.populate(farmer)
    farm.populate(farmeress)
    farm.populate(boy)
    farm.populate(milk_cow)
    farm.populate(stray_dog)
    print(farm.get_talk())
    farmer1 = French(['Jacob'], 'Anderson')
    farmer2 = English(['Will'], 'Jason')
    the_cat = Cat('Puss', farmer2)
    chat_errant = Cat("Wind")
    the_chicken = Chicken('Fat', farmer1)
    farm.populate(farmer1)
    farm.populate(farmer2)
    farm.populate(the_cat)
    farm.populate(chat_errant)
    farm.populate(the_chicken)
    print(farm.get_population())
