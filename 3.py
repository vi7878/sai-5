import pandas as pd

prices = pd.Series(
    [49.99, 120.00, 15.50, 399.00, 8.75, 250.00],
    index=["Навушники", "Клавіатура", "Мишка", "Монітор", "USB-кабель", "Веб-камера"]
)

print("Series із цінами на товари:")
print(prices)

label = "Монітор"
print(f"\nЦіна товару «{label}»:")
print(f"  prices.loc['{label}'] = {prices.loc[label]} грн")

position = 2
print(f"\nЦіна товару на позиції {position}:")
print(f"  prices.iloc[{position}] = {prices.iloc[position]} грн  →  товар: «{prices.index[position]}»")
