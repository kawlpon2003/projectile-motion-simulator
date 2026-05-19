import tkinter as tk
from tkinter import ttk
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# Create GUI window
root = tk.Tk()
root.title("Projectile Motion Simulator")

# Velocity slider
velocity_label = ttk.Label(root, text="Initial Velocity (m/s)")
velocity_label.pack()

velocity_slider = ttk.Scale(
    root,
    from_=10,
    to=100,
    orient='horizontal'
)

velocity_slider.set(30)
velocity_slider.pack()

result_label = ttk.Label(root, text="")
result_label.pack()

# Angle slider
angle_label = ttk.Label(root, text="Launch Angle (degrees)")
angle_label.pack()

angle_slider = ttk.Scale(
    root,
    from_=10,
    to=80,
    orient='horizontal'
)

angle_slider.set(45)
angle_slider.pack()

result_label = ttk.Label(root, text="")
result_label.pack()

# Physics calculations

def run_simulation():

    u = velocity_slider.get()

    angle = angle_slider.get()

    g = 9.81

    theta = np.radians(angle)

    T = (2 * u * np.sin(theta)) / g

    H = (u**2 * (np.sin(theta))**2) / (2 * g)

    R = (u**2 * np.sin(2 * theta)) / g

    result_label.config(
        text=f"Time: {T:.2f}s | Height: {H:.2f}m | Range: {R:.2f}m"
    )

    angles = [30, 45, 60, angle]

    fig, ax = plt.subplots()

    ax.set_title("Animated Projectile Motion Comparison")

    ax.set_xlabel("Horizontal Distance")

    ax.set_ylabel("Vertical Distance")

    ax.grid()

    projectiles = []

    max_range = 0

    max_height = 0

   
    # Create trajectories
    for ang in angles:

        theta = np.radians(ang)

        T = (2 * u * np.sin(theta)) / g

        t = np.linspace(0, T, 200)

        x = u * np.cos(theta) * t

        y = u * np.sin(theta) * t - 0.5 * g * t**2

        max_range = max(max_range, max(x))

        max_height = max(max_height, max(y))

        line, = ax.plot([], [], label=f"{ang:.1f}°")

        point, = ax.plot([], [], 'o')

        projectiles.append((x, y, line, point))
    

    ax.set_xlim(0, max_range + 5)

    ax.set_ylim(0, max_height + 5)

    ax.legend()

    # Animation function
    def update_projectiles(frame):

        artists = []

        for x, y, line, point in projectiles:

            if frame < len(x):

                line.set_data(x[:frame], y[:frame])

                point.set_data([x[frame]], [y[frame]])

                artists.extend([line, point])

        return artists

    anim = FuncAnimation(
        fig,
        update_projectiles,
        frames=200,
        interval=20,
        blit=True
    )

    plt.show()

run_button = ttk.Button(
    root,
    text="Run Simulation",
    command=run_simulation
)

run_button.pack(pady=10)
plt.close('all')
root.mainloop()
