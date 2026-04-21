class Planet:
    def __init__ (self, name, mass, distance_from_sun, moons):
        self.name = name
        self.mass = mass
        self.distance_from_sun = distance_from_sun
        self.moons = moons

    def get_moons(self):
        if len(self.moons) == 1:
            return f'{self.name} has 1 moon: {self.moons[0]}'
        else:
            return f'{self.name} has {len(self.moons)} moons: {", ".join(self.moons)}'
    
    def get_mass(self):
        return f'{self.name} has a mass of {self.mass} kg.'
    
    def get_distance_from_sun(self):
        return f'{self.name} is {self.distance_from_sun} million km from the sun.'
    
    def __str__(self):
        if len(self.moons) >= 1:
            return f"{self.name} is a planet with a mass of {self.mass} kg, located {self.distance_from_sun} million km from the sun, and has {len(self.moons)} moons: {', '.join(self.moons)}."
    
        else:
            return f"{self.name} is a planet with a mass of {self.mass} kg, located {self.distance_from_sun} million km from the sun, and has {len(self.moons)} moons."
    

mercury = Planet('Mercury', 3.3011e23, 57.91, [])
venus = Planet('Venus', 4.8675e24, 108.2, [])
earth = Planet('Earth', 5.97237e24, 149.6, ['moon'])
mars = Planet('Mars', 6.4171e23, 227.9, ['phobos', 'deimos'])
jupiter = Planet('Jupiter', 1.8982e27, 778.5, ['io', 'europa', 'ganymede', 'callisto'])
saturn = Planet('Saturn', 5.6834e26, 1433.5, ['mimas', 'enceladus', 'tethys', 'dione', 'rhea', 'titan', 'hyperion'])
uranus = Planet('Uranus', 8.6810e25, 2872.5, ['miranda', 'ariel', 'umbriel', 'titania', 'oberon'])
neptune = Planet('Neptune', 1.02413e26, 4495.1, ['triton', 'nereid'])

planets = [mercury, venus, earth, mars, jupiter, saturn, uranus, neptune]   



def calling_planet(question):
    question = question.lower().replace("?", "").replace(",", "").replace("'s", "")

    words = question.split()

    for planet in planets:
        if planet.name.lower() in words:
            return planet

    return None

def contains_keyword(question, keywords):
    words = question.lower().replace("?", "").replace(",", "").split()
    return any(word in words for word in keywords)