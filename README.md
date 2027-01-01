# Day 45: Learning Rate and Convergence

Part of my 100 Days of Machine Learning learning journal. These are my own
study notes and practice code for this day, written in my own words.

## What this topic is about

Today is about how step size decides whether training converges, crawls, or explodes. The goal is to understand the idea well enough to
explain it simply, use it in code, and know where it fits in a real machine
learning project. Small, correct examples matter more than memorised
definitions, so the practice file builds the core idea step by step on
synthetic data and prints the result.

## Key concepts

- Features, coefficients, and intercept
- Squared-error cost function
- Overfitting and regularisation
- Interpreting predictions in real units
- How learning rate and convergence connects to the days before and after it in this journal

## Worked example

Example: a coefficient of 2.5 for area means each extra square foot adds about 2.5 units to the predicted price, other features fixed.

## Practice file

`practice.py` contains an original, runnable Python demo for this topic.
It creates small synthetic data, applies the main idea of learning rate and convergence,
and prints the output so the result can be checked by running:

```bash
python practice.py
```

## Source credit

Learning reference (my fork): https://github.com/Pururajchauhan/100-days-of-machine-learning
The original course material belongs to its original author. The notes and
code in this repository are my own original practice, not copied material.
