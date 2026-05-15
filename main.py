import numpy as np


# створюємо одновимірний масив з 200 випадкових чисел від -100 до 100
arr = np.random.randint(-100, 101, size=200)

print("Початковий масив:")
print(arr)

# створюємо маску для вибору тільки додатних чисел
positive_mask = arr > 0

# фільтруємо масив за маскою
positive_numbers = arr[positive_mask]

print("\nДодатні числа:")
print(positive_numbers)
