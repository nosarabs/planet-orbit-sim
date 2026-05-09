import turtle
from solar_system import SolarSystem, Sun

solar_system = SolarSystem(width=1400, height=900)
sun = Sun(solar_system, mass=10_000)
sun.draw()

turtle.done()