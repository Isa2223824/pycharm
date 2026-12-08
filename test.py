# 模擬商品資料 (品名, 單價, 庫存數量, 已售出數量)
products = [
    {"name": "無線滑鼠", "price": 500, "stock": 30, "sold": 120},
    {"name": "機械鍵盤", "price": 2200, "stock": 15, "sold": 85},
    {"name": "USB-C 集線器", "price": 800, "stock": 40, "sold": 150},
    {"name": "螢幕掛燈", "price": 1200, "stock": 20, "sold": 60},
]

# 1. 計算每個商品的總庫存價值 (單價 * 庫存數量)
print("=== 1. 各商品總庫存價值 ===")
for item in products:
    inventory_value = item["price"] * item["stock"]
    print(f"{item['name']}: {inventory_value:,} 元")

# 2. 找出最暢銷商品 (依「已售出數量」最大值判斷)
best_seller = max(products, key=lambda x: x["sold"])
print(f"\n=== 2. 最暢銷商品 ===")
print(f"{best_seller['name']} (已售出 {best_seller['sold']} 件)")

# 3. 計算 9 折後的總收入 (加總所有商品的 單價 * 已售數量 * 0.9)
total_revenue = sum(item["price"] * item["sold"] for item in products)
discounted_revenue = total_revenue * 0.9
print(f"\n=== 3. 收入計算 ===")
print(f"原價總收入: {total_revenue:,} 元")
print(f"9折後總收入: {discounted_revenue:,.0f} 元")