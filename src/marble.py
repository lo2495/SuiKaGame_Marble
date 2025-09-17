from config import SIZES

class Marble:
    def __init__(self, x, y, type_id):
        self.x = x
        self.y = y
        self.vx = 0
        self.vy = 0
        self.type_id = type_id
        self.radius = SIZES[type_id]
        self.mass = self.radius ** 2  
        self.above_counter = 0  