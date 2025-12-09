import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# Data
t = np.linspace(0, 10, 1000)
y = np.sin(t)

# Create figure and line
fig, ax = plt.subplots()
ax.set_xlim(0, 10)
ax.set_ylim(-1.5, 1.5)

line, = ax.plot([], [], lw=2)

# Update function
def update(frame):
    line.set_data(t[:frame], y[:frame])
    return line,

# Animation
ani = FuncAnimation(fig, update, frames=len(t), interval=20)

plt.show()
