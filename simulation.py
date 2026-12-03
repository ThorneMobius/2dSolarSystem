import turtle
import math
from planet import Planet
from solar_system import SolarSystem
from sun import Sun
from UniversalGravity import UniversalGravity as U



class Simulation:
    def __init__(self, solar_system: SolarSystem, width: int, height: int,
                 num_periods: int):
        self.solar_system = solar_system
        self.width = width
        self.height = height
        self.num_periods = num_periods
        self.screen = turtle.Screen()
        self.screen.setup(width=self.width, height=self.height)
        self.screen.bgcolor("black")
        self.t = turtle.Turtle()
        self.t.hideturtle()

    def run(self):
        self.solar_system.show_planets()
        for _ in range(self.num_periods):
            self.solar_system.move_planets()
            self.solar_system.show_planets()

    def freeze(self):
        self.screen.exitonclick()

def main():
    solar_system = SolarSystem()
    num_periods = 2000
    simulation = Simulation(solar_system, 500, 500, num_periods)

    distance = 100
    orbit_time = num_periods * 0.001
    speed = 10 * math.pi * distance / orbit_time

    sun_mass = speed**2 * distance / U.G

    sol = Sun("Sol", 5000, sun_mass, 5000, 0, 0)
    solar_system.add_sun(sol)

    earth = Planet("EARTH", 100.0, 100.0, distance, distance, 0, 0, speed, "blue")
    solar_system.add_planet(earth)

    simulation.run()
    simulation.freeze()

if __name__ == "__main__":
    main()
