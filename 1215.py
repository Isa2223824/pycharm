import pandas as pd

# 1. 先用 list 建立 stock1
data = [120, 80, None, 60, 95, None, 110]
stock1 = pd.Series(data)

# 2. 加入索引建立 stock2
fruits = ["Apple", "Banana", "Orange", "Mango", "Grape", "Peach", "Melon"]
stock2 = pd.Series(data, index=fruits)

# 3. 將 stock2 轉為字典 stock3
stock3 = stock2.to_dict()

# 4. 輸出 stock1、stock2、stock3、Banana 庫存值
print("stock1")
print(stock1)
print()

print("stock2")
print(stock2)
print()

print("stock3")
print(stock3)
print()

print(f"Banana 庫存：{stock2['Banana']}")
print()

# 5. 計算缺失值
missing_check = stock2.isna()
missing_count = int(missing_check.sum())

print("缺失值檢查：")
print(missing_check)
print()
print(f"缺失值數量：{missing_count}")

# 6. 將 stock2 存檔為 0520_stock1.csv
stock2.to_csv("0520_stock1.csv", header=["stock"])