import pandas as pd
import matplotlib.pyplot as plt


df = pd.read_csv("API_SP.POP.TOTL_DS2_en_csv_v2_40826.csv")


df = df.dropna(axis=1, how='all')


df['2024'] = pd.to_numeric(df['2024'], errors='coerce')




df = df.dropna(subset=['2024'])


top10 = df.sort_values(by='2024', ascending=False).head(10)

plt.figure(figsize=(10,6))
plt.bar(top10['Country Name'], top10['2024'])
plt.xticks(rotation=45)
plt.xlabel("Country")
plt.ylabel("Population (2024)")
plt.title("Top 10 Countries by Population (2024)")
plt.tight_layout()
plt.show()


plt.figure(figsize=(8,5))
plt.hist(df['2024'], bins=20)
plt.xlabel("Population (2024)")
plt.ylabel("Number of Countries")
plt.title("Distribution of Population (2024)")
plt.show()