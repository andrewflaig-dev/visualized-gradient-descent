# Visualizing Gradient Descent: Mountain Pace Optimization
An end-to-end, from-scratch exploration of <b>gradient descent optimization</b> and <b>3D loss landscape visualization</b> built strictly in NumPy, Pandas, and Matplotlib, no fancy libraries other than for animation

Trained on over 9,000 real-world GPS tracks from <a href="https://www.kaggle.com/datasets/roccoli/gpx-hike-tracks?resource=download">GPX Hike Tracks by @roccoli on Kaggle</a>, which were originally recorded and posted on <a href="https://www.hikr.org">Hikr.org</a>. This project asks a simple question, "How long will this hike take me?" It uses two inputs, hiking distance and total elevation gain. This question stems off the historic 1892 <b>Naismith's Rule</b> and compares against it.

# Final Visualization
<img src="outputs/grad_descent_naismiths_rule.gif" alt="Final Gradient Descent" width="100%" /> 

<i>The descent trajectory (in crimson) navigates the Mean Squared Error (MSE) basin from an extreme initialization of weights, distance and elevation gain (-9, -9) to <b>0.378 hrs/mi, 0.863 hrs/kft.</b>, tracked by a live HUD.</i>

<i>*The initialization of these values is for demonstration purposes</i>

# Table Of Contents
- [What is this project?](#about)
- [Goals for this project](#goals)
- [What am I predicting?](#naismiths-rule)
- [What I did all this for](#final-visualization)

# About
I am an undergraduate at UW-Madison working towards a double major in sciences in <b>Computer Science and Data Science</b>.
I just finished (FA26) <a href="https://pages.cs.wisc.edu/~khodak/cs540fall2026/#course-info">CS 540, Introduction to Artificial Intelligence</a> and I have grown quite an interest in machine learning. I want to expand beyond the classroom and truly understand a core concept that is so important to the world of Artificial Intelligence and Machine Learning: Gradient Descent.

# Goals
Ongoing goal:
    
> Visualizing Gradient Descent with just numpy and pandas frameworks to express deep understanding of machine learning techniques.

- [Learn to Plot in 3-Dimensional Space](exploration/3D-Plot-Exploration/README.md)
- Learn how to animate a 3D graph
- [Learn how to visualize gradient descent](exploration/perform-gradient-descent/README.md)
- Refresh what I already know about gradient descent
- [Perform gradient descent on real world data](src/02_gradient_descent.py)
- Visualize that descent on the loss function

## Naismith’s Rule
Naismith's rule is used by hikers to estimate the time a hike will take based on the total elevation gain and total distance of the hike. The classic version allows about one hour per 3 miles, plus one hour per 2,000 feet of ascent. That makes a good fit for visualizing the descent, using these two parameters:

- **Feature:** the elevation gain (X) and distance (Y)
- **Target:** total hiking time

Note: There will be no bias in this prediction as a hike with 0 distance and 0 elevation gain will obviously take 0 hours.

## Results
| | Naismith's Rule | My model |
|---|---|---|
| Time per mile | 20 min | 23 min |
| Time per 1,000 ft of climbing | 30 min | 52 min |

My model predicts slower hikes than Naismith's Rule. One likely reason is that my times run from the start to the end of each GPS track, so they probably include breaks, while Naismith's Rule doesn't.

**What I learned:** My descent first stopped too early because the loss was barely changing along a flat valley. Tightening the tolerance from 1e-3 to 1e-9 let it reach the minimum.

