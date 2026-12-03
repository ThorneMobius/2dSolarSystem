import turtle


class Planet:
    def __init__(self, name: str, radius: float, mass: float,
                 distance: float, x: float, y: float,
                 vel_x: float, vel_y: float, color: str):
        self.name = name
        self.radius = radius
        self.mass = mass
        self.distance = distance
        self.x = x
        self.y = y
        self.vel_x = vel_x
        self.vel_y = vel_y
        self.t = turtle.Turtle()
        self.t.color(color)
        self.t.shape("circle")
        self.t.penup()
        self.t.goto(self.x, self.y)
        self.t.pendown()

    def get_mass(self) -> float:
        return self.mass

    def get_distance(self) -> float:
        return self.distance

    def get_x_pos(self) -> float:
        return self.x

    def get_x_vel(self) -> float:
        return self.vel_x

    def get_y_pos(self) -> float:
        return self.y

    def get_y_vel(self) -> float:
        return self.vel_y

    def set_x_vel(self, new_x_vel: float):
        self.vel_x = new_x_vel

    def set_y_vel(self, new_y_vel: float):
        self.vel_y = new_y_vel

    def move_to(self, new_x: float, new_y: float):
        self.x = new_x
        self.y = new_y
        self.t.goto(self.x, self.y)

    def __str__(self) -> str:
        return f"Planet(name={self.name}, mass={self.mass}, x={self.x}, y={self.y})"

    def __eq__(self, other):
        if not isinstance(other, Planet):
            return NotImplemented
        return self.name == other.name


def main():
    p1 = Planet("EARTH", 5.0, 100.0, 1000.0, 1.0, 1.0, 500.0, 100, "Green")
    p2 = Planet("EARTH", 5.0, 100.0, 1000.0, 1.0, 1.0, 500.0, 100, "Green")
    planets = [p1]
    print(p2 in planets)
    turtle.done()


if __name__ == "__main__":
    main()
