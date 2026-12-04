import numpy as np
import matplotlib.pyplot as plt

def vehicle_motion(u, a, t):
    position = u * t + 0.5 * a * t**2
    velocity = u + a * t
    return position, velocity

def get_float(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Enter a valid number")

u = get_float("Enter initial velocity: ")
a = get_float("Enter acceleration: ")
t_max = get_float("Enter time: ")

time = np.linspace(0, t_max, 100)

position = u*time + 0.5*a*time**2
velocity = u + a*time

plt.plot(time, position, label="Position")
plt.plot(time, velocity, label="Velocity")
plt.legend()
plt.grid()
plt.show()


