import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
matches = pd.read_csv("C:/Users/91739/OneDrive/sam/IPL data/matches.csv")

# Show data
print(matches.head())

# Analysis
matches['winner'].value_counts().plot(kind='bar')
plt.title("Winning Teams")
plt.show()