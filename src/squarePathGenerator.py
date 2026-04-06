class SquarePathGenerator:

    """
    Generates nested square paths around a given center point.
    Each square is expanded incrementally from the previous one.
    Returns an array of points which can be fed into a motion controller.
    """

    def __init__(self, initial_side_length, expansion_step, num_squares, step, center=(0,0)):
        """
        Docstring for __init__
        
        :param initial_side_length: Side length of the innermost square (meters)
        :param expansion_step: Increase in side length for each subsequent square (meters)
        :param num_squares: Total number of squares to generate
        :param step: Distance between each look-ahead point on the path
        :param center: Coordinate where payload lands
        """
        self.center = center
        self.initial_side_length = initial_side_length
        self.expansion_step = expansion_step
        self.num_squares = num_squares
        self.step = step

    def generate_path(self):
        """
        Generates the path points for all squares.
        Returns:
            list of (x, y) tuples
        """
        cx, cy = self.center
        points = []

        last_x = None
        last_y = None

        for n in range(self.num_squares):
            # Calculate side length for this square
            side = self.initial_side_length + n * self.expansion_step * 2

            # Bottom-left corner
            x_start = cx - side / 2
            y_start = cy - side / 2

            # Connect previous square to this one
            if last_x is not None:
                dx, dy = x_start - last_x, y_start - last_y
                dist = (dx**2 + dy**2)**0.5
                num_steps = max(1, int(dist // self.step))
                for s in range(1, num_steps + 1):
                    px = round(last_x + dx * (s / num_steps), 2)
                    py = round(last_y + dy * (s / num_steps), 2)
                    if not points or (px, py) != points[-1]:
                        points.append((px, py))

            # Corners of the square (clockwise)
            corners = [
                (x_start, y_start),                  # bottom-left
                (x_start + side, y_start),           # bottom-right
                (x_start + side, y_start + side),    # top-right
                (x_start, y_start + side),           # top-left
                (x_start, y_start)                   # back to bottom-left
            ]

            # Trace sides
            for i in range(4):
                x1, y1 = corners[i]
                x2, y2 = corners[i + 1]
                dx, dy = x2 - x1, y2 - y1
                dist = (dx**2 + dy**2)**0.5
                num_steps = max(1, int(dist // self.step))
                for s in range(num_steps + 1):
                    px = round(x1 + dx * (s / num_steps), 2)
                    py = round(y1 + dy * (s / num_steps), 2)
                    if not points or (px, py) != points[-1]:
                        points.append((px, py))

            last_x, last_y = x_start, y_start

        return points