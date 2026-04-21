import pandas as pd

K = 7

languages = [
    "Python",
    "JavaScript",
    "Java",
    "C++",
    "C#",
    "Go",
    "Rust"
]

series = pd.Series(languages, index=range(1, K + 1))

print(f"Series з {K} мовами програмування (індекси від 1 до {K}):")
print(series)
print(f"Кількість елементів: {len(series)}")
