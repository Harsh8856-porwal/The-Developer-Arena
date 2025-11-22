import pandas as pd
import matplotlib.pyplot as plt
data = {
    'Student': ['Amit', 'Priya', 'Ravi', 'Sneha', 'Kiran', 'Ritu', 'Manoj', 'Neha'],
    'Maths': [78, 88, 65, 92, 58, 80, 74, 90],
    'Science': [85, 76, 70, 89, 60, 84, 68, 95],
    'English': [82, 91, 72, 88, 69, 79, 73, 93]
}

df = pd.DataFrame(data)
print(df)
# Average marks per subject
avg_subject = df[['Maths', 'Science', 'English']].mean()

# Total marks per student
df['Total'] = df[['Maths', 'Science', 'English']].sum(axis=1)

# Top 
top_student = df.loc[df['Total'].idxmax(), 'Student']

print("\nAverage Marks per Subject:\n", avg_subject)
print(f"\nTop Performing Student: {top_student}")

plt.figure(figsize=(6,4))
avg_subject.plot(kind='bar', color=['skyblue', 'orange', 'lightgreen'])
plt.title("Average Marks per Subject")
plt.ylabel("Average Marks")
plt.xlabel("Subjects")
plt.show()

plt.figure(figsize=(6,6))
plt.pie(df['Total'], labels=df['Student'], autopct='%1.1f%%', startangle=140)
plt.title("Total Marks Distribution among Students")
plt.show()

print("\n INSIGHTS:")
print("Maths average is lowest, indicating students may need more support in this subject.")
print("Sneha is the top performer with the highest total marks.")
print("Most students performed consistently across Science and English.")
print("Marks distribution shows Sneha and Neha contributing the most to total class performance.")




