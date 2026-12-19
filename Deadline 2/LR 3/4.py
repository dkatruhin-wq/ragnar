```python
products = {
    "Ноутбук": {"price": 50000, "sold": 15},
    "Мышь": {"price": 1000, "sold": 45},
    "Клавиатура": {"price": 2500, "sold": 30},
    "Монитор": {"price": 30000, "sold": 8}
}

best_selling = max(products, key=lambda x: products[x]["sold"])
total_revenue = sum(item["price"] * item["sold"] for item in products.values())
top_revenue_product = max(products, key=lambda x: products[x]["price"] * products[x]["sold"])

print(f"Самый продаваемый товар: {best_selling}")
print(f"Общая выручка: {total_revenue}")
print(f"Товар с наибольшей выручкой: {top_revenue_product}")
```
