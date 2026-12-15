import pandas as pd

# 1. 使用「字典」建立 DataFrame
data_dict = {
    "Product": ["Apple", "Banana", "Orange", "Mango", "Grape", "Guava"],
    "Price": [30, 20, 25, 60, 45, 35],
    "Sales": [100, 150, 80, 60, 90, 54],
}
df_dict = pd.DataFrame(data_dict)

# 2. 使用「列表（子列表）」建立 DataFrame
data_list = [
    ["Apple", 30, 100],
    ["Banana", 20, 150],
    ["Orange", 25, 80],
    ["Mango", 60, 60],
    ["Grape", 45, 90],
    ["Guava", 35, 54],
]
df_list = pd.DataFrame(data_list, columns=["Product", "Price", "Sales"])

# 3. 觀察資料的前 5 筆與後 5 筆內容
print(df_dict.head(5))
print(df_dict.tail(5))

# 4. 計算數值欄位的統計資訊，並四捨五入至小數點後 2 位
stats = df_dict.describe().round(2)
print(stats)

# 5. 將統計資訊儲存為 0520_stock2.csv 檔案
stats.to_csv("0520_stock2.csv")