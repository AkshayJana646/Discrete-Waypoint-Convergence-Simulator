import matplotlib.pyplot as plt
import matplotlib.animation as animation
import os
from squarePathGenerator import SquarePathGenerator


def animate_path(center=(0, 0), initial_side_length=1, expansion_step=0.5, 
                 num_squares=5, step=0.05, fps=30, square_size=0.2, dpi=100):
    """
    Generate and animate a square path.
    
   
    :param fps: Animation speed (higher = faster)
    :param square_size: Size of moving square
    :param dpi: Output quality
    """
    # Generate path
    print("Generating path...")
    generator = SquarePathGenerator(initial_side_length, expansion_step, num_squares, step, center)
    points = generator.generate_path()
    x_points = []
    y_points = []
    for p in points:
        x_points.append(p[0])
        y_points.append(p[1])
    print(f"Generated {len(points)} points")

    # Setup plot
    fig, ax = plt.subplots(figsize=(8, 8))
    ax.set_aspect("equal")
    
    # Auto-scale axes
    x_range = max(x_points) - min(x_points)
    y_range = max(y_points) - min(y_points)
    padding = max(x_range, y_range) * 0.15
    ax.set_xlim(min(x_points) - padding, max(x_points) + padding)
    ax.set_ylim(min(y_points) - padding, max(y_points) + padding)
    ax.grid(True, alpha=0.3)
    ax.set_xlabel("X (m)")
    ax.set_ylabel("Y (m)")

    # Plot full path in gray
    ax.plot(x_points, y_points, 'lightgray', linewidth=1, alpha=0.5)
    
    # Plot center as black X
    ax.plot(center[0], center[1], 'kx', markersize=15, markeredgewidth=3, label='Center')
    ax.legend()

    # Create animated elements
    path_line, = ax.plot([], [], 'b-', linewidth=2)
    square = plt.Rectangle(
        (x_points[0] - square_size/2, y_points[0] - square_size/2),
        square_size, square_size, facecolor='red', edgecolor='darkred', linewidth=2
    )
    ax.add_patch(square)

    def init():
        path_line.set_data([], [])
        return path_line, square

    def update(frame):
        x, y = x_points[frame], y_points[frame]
        path_line.set_data(x_points[:frame+1], y_points[:frame+1])
        square.set_xy((x - square_size/2, y - square_size/2))
        
        # Turn green
        if frame == len(points) - 1:
            square.set_facecolor('green')
  
        
        ax.set_title("Expanding Square Search Pattern", fontweight="bold")
        return path_line, square

    # Create animation
    print("Creating animation")
    ani = animation.FuncAnimation(fig, update, frames=len(points), init_func=init,
                                 blit=True, interval=1000//fps, repeat=True)

    output_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "output", "square_path.gif"))
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    print(f"Saving... (FPS: {fps}, Frames: {len(points)})")
    ani.save(output_path, writer="pillow", fps=fps, dpi=dpi)
    print(f"Saved in {output_path}")
    plt.close(fig)


def main():
    """Run animation with default settings."""
    animate_path(
        center=(0, 0),
        initial_side_length=1,
        expansion_step=0.5,
        num_squares=5,
        step=0.05,
        fps=30,
        square_size=0.2,
        dpi=80
    )


main()