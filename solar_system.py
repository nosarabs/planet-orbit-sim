import turtle
import math
import itertools

class SolarSystemBody(turtle.Turtle):
    min_display_size = 20 # it's the minimum display size for the body, if the mass is less than the minimum display size, the body will not be displayed
    display_log_base = 1.1 # base for the logarithm used to convert from mass to display size
    def __init__(self, solar_system, mass, position=(0,0), velocity=(0,0)):
        super().__init__()
        self.mass = mass
        self.setposition(position)
        self.velocity = velocity
        self.display_size = max(
            math.log(self.mass, self.display_log_base), 
            self.min_display_size
            ) 

        self.penup()
        self.hideturtle()

        solar_system.add_body(self)
    
    def draw(self):
        self.clear()
        self.dot(self.display_size)

    def move(self):
        self.setx(self.xcor() + self.velocity[0]) # update the x-coordinate of the body
        self.sety(self.ycor() + self.velocity[1]) # update the y-coordinate of the body

class Sun(SolarSystemBody):
    def __init__(self, solar_system, mass, position=(0,0), velocity=(0,0)):
        super().__init__(solar_system, mass, position, velocity)
        self.color("yellow")

class Planet(SolarSystemBody):
    colors = itertools.cycle(["red", "blue", "green"])
    def __init__(self, solar_system, mass, position=(0,0), velocity=(0,0)):
        super().__init__(solar_system, mass, position, velocity)
        self.color(next(Planet.colors))

class SolarSystem:
    def __init__(self, width, height):
        self.solar_system = turtle.Screen()
        self.solar_system.tracer(0)
        self.solar_system.setup(width, height)
        self.solar_system.bgcolor("black")
        
        self.bodies = []

    def add_body(self, body):
        self.bodies.append(body)
    
    def remove_body(self, body):
        body.clear()
        self.bodies.remove(body)

    def update_all(self):
        for body in self.bodies:
            body.move()
            body.draw()
        self.solar_system.update()

    @staticmethod
    def accelerate_due_to_gravity(
            first: SolarSystemBody,
            second: SolarSystemBody,
    ):
        force = first.mass * second.mass / first.distance(second) ** 2
        angle = first.towards(second)
        reverse = 1 
        for body in first, second:
            acceleration = force / body.mass
            acc_x = acceleration * math.cos(math.radians(angle))
            acc_y = acceleration * math.sin(math.radians(angle))
            body.velocity = (
                body.velocity[0] + (reverse * acc_x),
                body.velocity[1] + (reverse * acc_y),
            )
            reverse = -1 # sign flipper that makes gravity pull the two bodies toward each other instead of both in the same direction

    def check_collision(self, first, second):
        if isinstance(first, Planet) and isinstance(second, Planet): # don't check for collision between two planets
            return
        if first.distance(second) < first.display_size/2 + second.display_size/2:
            for body in first, second:
                if isinstance(body, Planet):
                    self.remove_body(body)

    def calculate_all_body_interactions(self):
        bodies_copy = self.bodies.copy()
        for idx, first in enumerate(bodies_copy):
            for second in bodies_copy[idx + 1:]: # iterating through the part of the list that comes after the current item
                self.accelerate_due_to_gravity(first, second)
                self.check_collision(first, second)