import turtle
import time
from solar_system import SolarSystem, Sun, Planet

solar_system = SolarSystem(width=1400, height=900)

# Star system with 2 planes
# sun = Sun(solar_system, mass=10000)
# planets = [Planet(solar_system, mass=1, position=(-350,0), velocity=(0,5)),
#            Planet(solar_system, mass=2, position=(-270,0), velocity=(0,7))]

# Binary star system
suns = (
    Sun(solar_system, mass=10_000, position=(-200, 0), velocity=(0, 3.5)),
    Sun(solar_system, mass=10_000, position=(200, 0), velocity=(0, -3.5)),
)

while True:
    # solar_system.accelerate_due_to_gravity(sun, planet)
    solar_system.calculate_all_body_interactions()
    solar_system.update_all()
    time.sleep(0.02) 

turtle.done()