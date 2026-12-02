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

w_elev = -9 # setting these values at 'extremes' for better vizualization of gradient descent
w_dist = -9

M = len(y_time)
learning_rate = 0.001
epochs = 600

w_dist_history = [w_dist]
w_elev_history = [w_elev]
loss_history = [np.mean(((w_dist * x_dist + w_elev * x_elev) - y_time) ** 2)]

for epoch in range(epochs): # grad descent
    y_pred = w_dist * x_dist + w_elev * x_elev
    error = y_pred - y_time

    grad_dist = (2 / M) * np.sum(error * x_dist)
    grad_elev = (2 / M) * np.sum(error * x_elev)

    w_dist -= learning_rate * grad_dist
    w_elev -= learning_rate * grad_elev

    new_pred = w_dist * x_dist + w_elev * x_elev
    curr_loss = np.mean((new_pred - y_time) ** 2)

    w_dist_history.append(w_dist)
    w_elev_history.append(w_elev)
    loss_history.append(curr_loss)

# Lets graph now bang
fig = plt.figure()
ax = fig.add_subplot(projection="3d")

ax.set_xlabel("Weight of Elevation")
ax.set_ylabel("Weight of Distance")
ax.set_zlabel("Loss Function (MSE)")

w_elev_range = np.linspace(-10, 10, 100) # get a wide range to better vizualize data
w_dist_range = np.linspace(-10, 10, 100)

X, Y = np.meshgrid(w_elev_range, w_dist_range)

predictions = Y[:,:,None] * x_dist + X[:,:,None] * x_elev
Z = np.mean((predictions - y_time) ** 2, axis=2)

ax.plot_surface(X, Y, Z,
                cmap=cm.plasma,
                linewidth=0,
                alpha=0.75,
                antialiased=True)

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

ax.view_init(elev=32, azim=125)

def update(frame):
    curr_x_trail = w_elev_history[:frame+1]
    curr_y_trail = w_dist_history[:frame+1]
    curr_z_trail = loss_history[:frame+1]

    grad_line.set_data(curr_x_trail, curr_y_trail)
    grad_line.set_3d_properties(curr_z_trail)

    lead_point.set_data([w_elev_history[frame]], [w_dist_history[frame]])
    lead_point.set_3d_properties(loss_history[frame])

    ax.view_init(elev=32, azim=125 + frame * 0.25) 
    return grad_line, lead_point

anim = FuncAnimation(
        fig,
        update,
        frames=len(w_elev_history),
        interval=25,
        blit=False,
        repeat=True
    )

# everything looks good now its time to make this thing look pretty
# dark mode
fig.patch.set_facecolor('#0d1117')
ax.set_facecolor('#0d1117')

for pane in [ax.xaxis.pane, ax.yaxis.pane, ax.zaxis.pane]:
    pane.fill = False
    pane.set_edgecolor('#30363d')

ax.grid(color='#30363d', linestyle=':', linewidth=0.8)


plt.show()

