import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the CSV file
new = pd.read_csv('student_scores.csv')

# Preview the data
print("Data preview = ")
print(new.head())

# Calculate and print average scores
print("\nAverage scores = ")
print("Maths:", new['Math'].mean())
print("Science:", new['Science'].mean())
print("English:", new['English'].mean())

# Bar chart of average scores
subjects = ['Maths', 'Science', 'English']  # Fixed typo: 'Englsih' → 'English'
average = [new['Math'].mean(), new['Science'].mean(), new['English'].mean()]
plt.bar(subjects, average, color=['red', 'orange', 'skyblue'])
plt.title('Average Score of Subjects')
plt.ylabel('Score')
plt.ylim(0, 100)
plt.show()

# Scatter plot: Maths vs Science
plt.scatter(new['Math'], new['Science'], color='blue') 
plt.xlabel('Maths')
plt.ylabel('Science')
plt.grid(True)
plt.show()

# Seaborn heatmap of subject correlations
correlation = new[['Math', 'Science', 'English']].corr()
sns.heatmap(correlation, annot=True, cmap='coolwarm')
plt.title('Subject Correlation Heatmap')
plt.show()
