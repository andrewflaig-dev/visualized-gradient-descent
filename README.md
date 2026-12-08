# Visualizing Gradient Descent: Mountain Pace Optimization
An end-to-end, from-scratch exploration of <b>gradient descent optimization</b> and <b>3D loss landscape visualization</b> built strictly in NumPy and Matplotlib, no fancy libraries other than for animation

Trained on over 9,000 real-world GPS tracts from <a href="https://www.kaggle.com/datasets/roccoli/gpx-hike-tracks?resource=download">@roccoli GPX Hike Tracks on Kaggle</a> from which the user scraped from <a href="hikr.org">Hikr.org</a>. This project derives the basic question, "How long will this hike take me?" based on the parameters of hiking distance and total elevation gain. This question stems off the historic 1892 <b>Naismith's Rule</b> and compares against it.

# Final Vizualization
<img src="outputs/grad_descent_naismiths_rule.gif" alt="Final Gradient Descent" width="100%" /> 

<i>The descent trajectory (in crimson) navigates the Mean Squared Error (MSE) basin from an extreme intialization of weights, distance and elevation gain (-9, -9) to <b>0.4739 hrs/mi, 0.6187 hrs/kft</b>, tracked by a live HUD.</i>

<i>*The initialization of these values is for demonstration purposes</i>

# Table Of Contents
- [What is this project?](#about)
- [Goals for this project](#goals)
- [What am I predicting?](#naismiths-rule)
- [What I did all this for](#final-graph)

# About
I am an undergraduate at UW-Madison working towards a double major in sciences in <b>Computer Science and Data Science</b>.
I am currently (FA26) enrolled in <a href="https://pages.cs.wisc.edu/~khodak/cs540fall2026/#course-info">CS 540, Introduction to Artificial Intelligence</a> and I have grown quite an interest into machine learning. I want to expand beyond the classroom and truely understand core concepts of so important to the world of Artificial Intellegence and Machine Learning: Gradient Descent.

# Goals
Ever lingering goal:
    
    Visualizing Gradient Descent with just numpy and pandas frameworks to express deep understanding of machine learning techniques.

<li><a href="exploration/3D-Plot-Exploration/README.md">Learn to Plot in 3-Dimensional Space</a></li>
<li>Learn how to animate a 3D graph</li>
<li><a href="exploration/perform-gradient-descent/README.md">Learn how to visualize gradient descent</a></li>
<li>Refresh what I already know about gradient descent</li>
<li><a href="src/README.md">Perform gradient descent on real world data</a></li>
<li>Visualize that descent on the loss function</li>

## Naismith’s Rule
Naismith's rule is used by hikers to estimate the time a hike will take based on the total elevation gain and total distance of the hike. This would be perfect for visualizng the descent as we have..

    Feature: the elevation gain (X) and distance (Y)
    Target: total hiking time

Note: There will be no bias in this prediction as a hike with 0 distance and 0 elevation gain will obviously take 0 hours.


