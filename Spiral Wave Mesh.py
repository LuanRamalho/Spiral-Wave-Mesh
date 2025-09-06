import matplotlib.pyplot as plt, numpy as np

theta = np.linspace(0, 10*np.pi,1000)
r = np.linspace(0, 5, 1000)
x = r*np.cos(5*theta)
y = r*np.sin(5*theta)
plt.scatter(x, y, c=theta, cmap="cool", s=2)
plt.axis("equal")
plt.show()
