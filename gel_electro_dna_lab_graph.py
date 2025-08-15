#Code returns a graph for a chemistry lab report

import matplotlib.pyplot as plt
import numpy as np
import os
from pathlib import Path

# Data
distance = [10, 20, 30, 40, 50, 60, 70]
base_pairs = [1000, 800, 600, 400, 200, 100, 50]

# Create the plot
plt.figure(figsize=(10, 6))
plt.plot(distance, base_pairs, marker='o', linestyle='-', color='b')

# perform linear regression
coefficients = np.polyfit(distance, base_pairs, 1)
polynomial = np.poly1d(coefficients)

# create linear fit line
x_fit = np.linspace(min(distance), max(distance), 100)
y_fit = polynomial(x_fit)

# plot linear fit line 
plt.plot(x_fit, y_fit, color='r', label='Line of best fit')

# Add labels and title
plt.xlabel('Distance Traveled (mm)')
plt.ylabel('Base Pair Size (bp)')
plt.title('Base Pair Size vs Distance Traveled in Electrophoresis')
plt.legend()
plt.grid(True)

# Show the plot
plt.grid(True)

# Save the plot to the desktop
desktop_path = Path.home() / "Desktop" / "python_dna_plot.pdf" 
#desktop_path = Path("C:/Users/ingrid peters/dna_plot.pdf")
plt.savefig(desktop_path)

#show the plot
plt.show()



