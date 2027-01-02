import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, PillowWriter
from matplotlib import cm
from pathlib import Path

PROJECT_FOLDER = Path(__file__).resolve().parent.parent
PATH = PROJECT_FOLDER / "data" / "processed" / "cleaned_hike_data.csv"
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
tol = 1e-9             # lets make the descent go until convergence now
max_epochs = 5000

w_dist_history = [w_dist]
w_elev_history = [w_elev]
loss_history = [np.mean(((w_dist * x_dist + w_elev * x_elev) - y_time) ** 2)]

for epoch in range(max_epochs): # grad descent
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

    # check for convergence or minimal change
    grad_norm = np.sqrt(grad_dist ** 2 + grad_elev ** 2)
    loss_diff = abs(loss_history[-2] - curr_loss)
    if grad_norm < tol or loss_diff < tol:
        break

# Lets graph now bang
# set up the figure
fig = plt.figure(figsize=(10, 7))
fig.patch.set_facecolor('#0d1117')
ax = fig.add_subplot(projection="3d")
ax.set_facecolor('#0d1117')
ax.view_init(elev=25, azim=130)
ax.set_title("Gradient Descent Trajectory on Hiking Pace Loss Surface\n" 
             r"$\bf{Parameters:}$ Distance (hrs/mi) vs. Elevation (hrs/kft) $\rightarrow$ MSE Loss", 
             fontsize=15, color="#e6edf3", pad=25)

# panes and grid
for pane in [ax.xaxis.pane, ax.yaxis.pane, ax.zaxis.pane]:
    pane.fill = False
    pane.set_edgecolor('#30363d')
ax.grid(color='#30363d', linestyle=':', linewidth=0.8)

# axis work
ax.set_xlabel("Weight of Elevation", color="#8b949e", labelpad=15)
ax.set_ylabel("Weight of Distance", color="#8b949e", labelpad=15)
ax.set_zlabel("Loss Function (MSE)", color="#8b949e", labelpad=20)
ax.tick_params(colors="#8b949e", labelsize=8)

# Create data
w_elev_range = np.linspace(-10, 10, 100) # get a wide range to better vizualize data
w_dist_range = np.linspace(-10, 10, 100)
X, Y = np.meshgrid(w_elev_range, w_dist_range)

predictions = Y[:,:,None] * x_dist + X[:,:,None] * x_elev
Z = np.mean((predictions - y_time) ** 2, axis=2)

# plot the surface
ax.plot_surface(X, Y, Z,
                cmap=cm.plasma,
                linewidth=0,
                alpha=0.75,
                antialiased=True)

# set up for animation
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

hud_text = ax.text2D(0.80, 0.85, "", 
                     transform=ax.transAxes,
                     color="white",
                     fontsize=9,
                     family="monospace",
                     bbox=dict(boxstyle="round,pad=0.5", facecolor="#161b22", edgecolor="#30363d", alpha=0.85))

# animate!
def update(frame):
    curr_x_trail = w_elev_history[:frame+1]
    curr_y_trail = w_dist_history[:frame+1]
    curr_z_trail = loss_history[:frame+1]

    grad_line.set_data(curr_x_trail, curr_y_trail)
    grad_line.set_3d_properties(curr_z_trail)

    lead_point.set_data([w_elev_history[frame]], [w_dist_history[frame]])
    lead_point.set_3d_properties(loss_history[frame])

    ax.view_init(elev=32, azim=125 + frame * 0.25) 

    #update tracker
    hud_text.set_text(f"Epoch:  {frame:4d} / {len(w_elev_history)-1}\n" 
                      f"w_elev: {w_elev_history[frame]:6.3f} hrs/kft\n" 
                      f"w_dist: {w_dist_history[frame]:6.3f} hrs/mile\n" 
                      f"MSE: {loss_history[frame]:7.2f}")
    
    return grad_line, lead_point, hud_text

step = max(1, len(w_elev_history) // 300) # improves animation for large epochs
anim = FuncAnimation(
        fig,
        update,
        frames=range(0, len(w_elev_history), step),
        interval=25,
        blit=False,
        repeat=True
    )

writer = PillowWriter(fps=25)
anim.save(PROJECT_FOLDER / "outputs" / "grad_descent_naismiths_rule.gif", writer=writer, dpi=100)