"""
Day 45: Learning Rate and Convergence
100 Days of Machine Learning - original practice code by Pururaj Chauhan.
Reference fork: https://github.com/Pururajchauhan/100-days-of-machine-learning
(original course material belongs to its original author; this code is my own)
"""

import numpy as np

rng = np.random.default_rng(45)
area = rng.integers(500, 3000, 60).astype(float)          # square feet
price = 1200 * area + rng.normal(0, 250000, 60)            # synthetic prices

# Least-squares line fit: price = slope * area + intercept
slope, intercept = np.polyfit(area, price, 1)
pred = slope * area + intercept
mae = np.mean(np.abs(price - pred))
rmse = np.sqrt(np.mean((price - pred) ** 2))
r2 = 1 - np.sum((price - pred) ** 2) / np.sum((price - price.mean()) ** 2)

print("Topic: Learning Rate and Convergence")
print(f"Fitted line: price = {slope:.1f} * area + {intercept:.0f}")
print(f"MAE = {mae:,.0f} | RMSE = {rmse:,.0f} | R-squared = {r2:.3f}")
print(f"Predicted price for 1500 sq ft: {slope * 1500 + intercept:,.0f}")
