import turtle
import time
from solar_system import SolarSystem, Sun, Planet

solar_system = SolarSystem(width=1400, height=900)
sun = Sun(solar_system, mass=10_000)
planet = Planet(solar_system, mass=1, position=(-350,0), velocity=(0,5))

while True:
    solar_system.accelerate_due_to_gravity(sun, planet)
    solar_system.update_all()
    time.sleep(0.02) 

turtle.done()