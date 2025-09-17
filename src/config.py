WIDTH = 400
HEIGHT = 600
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BOX_LEFT = 20
BOX_RIGHT = WIDTH - 20
BOX_BOTTOM = HEIGHT - 20
BOX_TOP = 100  # Game over line

# Physics constants
GRAVITY = 0.2
FRICTION = 0.95
RESTITUTION = 0.4

# Marble types, sizes, and colors
MARBLE_TYPES = ['Marble1', 'Marble2', 'Marble3', 'Marble4', 'Marble5', 'Marble6', 'Marble7', 'Marble8', 'Marble9', 'Marble10', 'Marble11']
SIZES = [22, 30, 37, 45, 52, 60, 67, 75, 82, 90, 105]
COLORS = [(200, 0, 0), (255, 100, 100), (128, 0, 128), (255, 165, 0), (255, 140, 0), (255, 0, 0),
          (154, 205, 50), (255, 218, 185), (255, 165, 0), (0, 255, 0), (0, 128, 0)]

# Delay after drop (in milliseconds)
DROP_DELAY = 1000