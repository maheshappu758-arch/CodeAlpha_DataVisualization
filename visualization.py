import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("data.csv")

# Histogram - Math Score
sns.histplot(df['math score'], kde=True)
plt.title("Math Score Distribution")
plt.show()

# Count Plot - Gender
sns.countplot(x='gender', data=df)
plt.title("Gender Count")
plt.show()

# Scatter Plot - Reading vs Writing
sns.scatterplot(x='reading score', y='writing score', data=df)
plt.title("Reading Score vs Writing Score")
plt.show()

# Box Plot - Math Score by Gender
sns.boxplot(x='gender', y='math score', data=df)
plt.title("Math Score by Gender")
plt.show()