import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, PillowWriter
from matplotlib import cm

PATH = "/Users/andrewflaig/Visualized-Gradient-Descent/visualized-gradient-descent/data/processed/cleaned_hike_data.csv"
hike_data = pd.read_csv(PATH)

x_elev = hike_data["elevation_gain(feet)"].to_numpy()
x_dist = hike_data["distance(miles)"].to_numpy()
y_time = hike_data["elapsed_time(hours)"].to_numpy()

# Normalize the data
x_elev = x_elev / 1000 # turn into thousands of feet to be better

w_elev = 0.5
w_dist = 0.5

M = len(y_time)
learning_rate = 0.001
epochs = 100

w_dist_history = [w_dist]
w_elev_history = [w_elev]
loss_history = [np.mean(((w_dist * x_dist + w_elev * x_elev) - y_time) ** 2)]

for epoch in range(epochs):
    y_pred = w_dist * x_dist + w_elev * x_elev
    error = y_pred - y_time

    grad_dist = (2 / M) * np.sum(error * x_dist)
    grad_elev = (2 / M) * np.sum(error * x_elev)

    w_dist -= learning_rate * grad_dist
    w_elev -= learning_rate * grad_elev

    curr_loss = np.mean(error ** 2)
    w_dist_history.append(w_dist)
    w_elev_history.append(w_elev)
    loss_history.append(curr_loss)

# Lets graph now bang
fig = plt.figure()
ax = fig.add_subplot(projection="3d")

ax.set_xlabel("Weight of Elevation")
ax.set_ylabel("Weight of Distance")
ax.set_zlabel("Loss Function (MSE)")

w_elev_range = np.linspace(0, 1.2, 100) # allows our values to lay around the center of the graph
w_dist_range = np.linspace(0, 1.0, 100)

X, Y = np.meshgrid(w_elev_range, w_dist_range)
Z = loss_history

ax.plot_surface(X, Y, Z,
                cmap=cm.plasma,
                linewidth=0,
                alpha=0.75,
                antialiased=True)

plt.show()

grad_line, = ax.plot([], [], [],      # Starts empty so x,y,z must be empty
                        color="crimson",
                        linewidth=3,
                        alpha=0.9,
                        zorder=10,
                        label="Decent Trajectory")

lead_point, = ax.plot([], [], [],      # Starts empty so x,y,z must be empty
                        marker="o",
                        markersize=9,
                        markerfacecolor="silver",
                        markeredgecolor="k",
                        markeredgewidth=1.2,
                        zorder=11,
                        label="Current State")
