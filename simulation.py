import turtle
from sun import Sun
from planet import Planet


class Simulation:
    def __init__(self, solar_system, width, height, num_periods):
        self.__solar_system = solar_system
        self.__width = width
        self.__height = height
        self.__num_periods = num_periods
        self.__t = turtle.Turtle()
        self.__t.hideturtle()
        self.__screen = turtle.Screen()
        self.__screen.setup(width = self.__width, height=self.__height)
        self.__screen.bgcolor("black")
        self.__t.clear()


    def run(self):
        self.__solar_system.show_planets()
        for a_move in range(self.__num_periods):
            self.__solar_system.move_planets()
    def freeze(self):
        self.__screen.exitonclick()

if __name__ == '__main__':
    from solar_system import SolarSystem
    solar_system = SolarSystem()
    simulation = Simulation(solar_system, width=500, height=500, num_periods=2000)

    sol = Sun("SOL", radius=5000, mass=1000000000000000, temp=5800, x=0, y=0)

    solar_system.add_sun(sol)

    mercury = Planet("Mercury", radius=20.0, mass=50.0, distance=35, x=0, y=35, vel_x=42.3, vel_y=0, color="gray")
    solar_system.add_planet(mercury)

    venus = Planet("Venus", radius=40.0, mass=80.0, distance=55, x=0, y=55, vel_x=33.7, vel_y=0, color="orange")
    solar_system.add_planet(venus)

    earth = Planet("Earth", radius=50.0, mass=100.0, distance=75, x=0, y=75, vel_x=28.9, vel_y=0, color="blue")
    solar_system.add_planet(earth)

    mars = Planet("Mars", radius=35.0, mass=90.0, distance=100, x=0, y=100, vel_x=25.0, vel_y=0, color="red")
    solar_system.add_planet(mars)

    jupiter = Planet("Jupiter", radius=80.0, mass=300.0, distance=150, x=0, y=150, vel_x=20.4, vel_y=0, color="tan")
    solar_system.add_planet(jupiter)

    saturn = Planet("Saturn", radius=70.0, mass=250.0, distance=200, x=0, y=200, vel_x=17.7, vel_y=0, color="gold")
    solar_system.add_planet(saturn)

    uranus = Planet("Uranus", radius=60.0, mass=200.0, distance=250, x=0, y=250, vel_x=15.8, vel_y=0, color="lightblue")
    solar_system.add_planet(uranus)

    simulation.run()
    