#!/usr/bin/env python
# coding: utf-8

# In[1]:


import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress


def draw_plot():
    # Load data
    df = pd.read_csv("epa-sea-level.csv")

    # Create figure and axis
    fig, ax = plt.subplots()

    # Scatter plot (actual data)
    ax.scatter(df["Year"], df["CSIRO Adjusted Sea Level"], label="Data")

    # First line of best fit (all data)
    res = linregress(df["Year"], df["CSIRO Adjusted Sea Level"])
    x_all = range(df["Year"].min(), 2051)
    y_all = [res.slope * x + res.intercept for x in x_all]
    ax.plot(x_all, y_all, color="red", label="Best fit (all data)")

    # Second line of best fit (from year 2000 onward)
    df_2000 = df[df["Year"] >= 2000]
    res_2000 = linregress(df_2000["Year"], df_2000["CSIRO Adjusted Sea Level"])
    x_2000 = range(2000, 2051)
    y_2000 = [res_2000.slope * x + res_2000.intercept for x in x_2000]
    ax.plot(x_2000, y_2000, color="green", label="Best fit (2000+)")

    # Labels and title
    ax.set_xlabel("Year")
    ax.set_ylabel("Sea Level (inches)")
    ax.set_title("Rise in Sea Level")

    # Save image and return figure
    plt.savefig("sea_level_plot.png")
    return fig


# In[ ]:




