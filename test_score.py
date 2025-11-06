from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from shiny.express import ui, input, render

# file_path = Path(__file__).parent / "test_scores.csv"
file_path = "students.csv"
df = pd.read_csv(file_path)

with ui.sidebar():
    ui.input_slider("n", "N", 0, 100, 20)


@render.plot(alt="A histogram")
def histogram():
    test_score = df["Score"].values
    plt.hist(test_score, input.n(), density = True)
    
    # np.random.seed(19680801)
    # x = 100 + 15 * np.random.randn(437)
    # plt.hist(x, input.n(), density=True)
