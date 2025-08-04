import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


data = {
    'Age': [23, 45, 34, 25, 67, 38, 22, 41, 55, 30, 40, 35, 29, 60, 48, 50, 26, 28, 70, 19],
    'Gender': ['Male', 'Female', 'Male', 'Female', 'Male', 'Female', 'Male', 'Female', 'Male', 'Female',
               'Male', 'Female', 'Male', 'Female', 'Male', 'Female', 'Male', 'Female', 'Male', 'Female']
}
df = pd.DataFrame(data)


plt.figure(figsize=(8, 5))
sns.histplot(df['Age'], bins=8, kde=True, color='skyblue')
plt.title('Age Distribution')
plt.xlabel('Age')
plt.ylabel('Frequency')
plt.tight_layout()
plt.show()


plt.figure(figsize=(6, 4))
sns.countplot(x='Gender', data=df, palette='pastel')
plt.title('Gender Distribution')
plt.xlabel('Gender')
plt.ylabel('Count')
plt.tight_layout()
plt.show()
