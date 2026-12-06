import pandas as pd
df=pd.read_csv('data/SampleSuperstore.csv')
print(df.head())
print(df.columns.tolist())
df.info()
#  عدد الصفوف المكررة
print("Duplicates:", df.duplicated().sum())

#  إزالة التكرارات 
df = df.drop_duplicates()

#  عرض إحصائيات سريعة للأعمدة الرقمية
print(df.describe())

 #عرض أول صف
print(df.iloc[0])
# حساب هامش الربح بالنسبة المئوية
df["Profit_Margin"] = (df["Profit"] / df["Sales"]) * 100

# التأكد من أن Sales وProfit أرقام صحيحة والتأكد من عدم وجود قيم فارغة
print("Missing values:\n", df.isnull().sum())
print("\nSample with Profit_Margin:")
print(df[["City", "Category", "Sales", "Profit", "Profit_Margin"]].head())

# 1. حساب هامش الربح
df["Profit_Margin"] = (df["Profit"] / df["Sales"]) * 100

# 2. تحليل المبيعات والأرباح حسب Category
cat_summary = df.groupby("Category")[["Sales", "Profit"]].sum().sort_values(by="Sales", ascending=False)
print("Summary by Category:\n", cat_summary)

# 3. تحليل المبيعات والأرباح حسب Region
reg_summary = df.groupby("Region")[["Sales", "Profit"]].sum().sort_values(by="Sales", ascending=False)
print("\nSummary by Region:\n", reg_summary)