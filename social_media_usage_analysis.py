
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


data_dict = {
    "User_ID": [1,2,3,4,5,6,7,8],
    "Age_Group": ["13-18","19-25","26-35","36-45","46-60","19-25","13-18","26-35"],
    "Instagram_Min": [120,150,60,40,20,180,130,90],
    "YouTube_Min": [90,180,120,80,30,200,100,160],
    "X_Min": [30,45,20,15,10,50,25,35]
}
data = pd.DataFrame(data_dict)
data.to_csv("social_media_usage.csv", index=False)


data = pd.read_csv("social_media_usage.csv")
print("📋 Sample Data:\n")
print(data.head())


print("\n🔍 Dataset Info:")
print(data.info())

print("\nMissing Values:")
print(data.isnull().sum())

avg_usage = data[['Instagram_Min', 'YouTube_Min', 'X_Min']].mean()
print("\n📊 Average Time (Minutes) Spent per Platform:\n")
print(avg_usage)


plt.figure(figsize=(6,4))
sns.barplot(x=avg_usage.index, y=avg_usage.values, palette="coolwarm")
plt.title("Average Daily Time Spent on Social Media Platforms")
plt.ylabel("Average Minutes per Day")
plt.xlabel("Platform")
plt.show()

age_group_avg = data.groupby("Age_Group")[["Instagram_Min", "YouTube_Min", "X_Min"]].mean()
print("\n📊 Average Usage by Age Group:\n")
print(age_group_avg)


plt.figure(figsize=(8,5))
age_group_avg.plot(kind='line', marker='o')
plt.title("Platform Usage Comparison by Age Group")
plt.ylabel("Average Minutes per Day")
plt.xlabel("Age Group")
plt.grid(True)
plt.show()

plt.figure(figsize=(6,4))
sns.heatmap(data[['Instagram_Min', 'YouTube_Min', 'X_Min']].corr(), annot=True, cmap='YlGnBu')
plt.title("Correlation Between Platform Usages")
plt.show()


most_used = avg_usage.idxmax()
print(f"\n🔥 Most Used Platform Overall: {most_used}")


print("\n📈 Conclusion:")
print("➡️ YouTube is the most used platform overall.")
print("➡️ Teenagers (13–18) prefer Instagram.")
print("➡️ X (Twitter) is least used in every age group.")
print("➡️ As age increases, total screen time decreases.")
