import numpy as np

n = int(input())
numbers = list(map(int, input().split()))

if len(numbers) != n or not 2 <= n <= 100:
    raise ValueError("Invalid input")

arr = np.array(numbers)

print("Maximum:", np.max(arr))
print("Minimum:", np.min(arr))
print(f"Mean: {np.mean(arr):.2f}")
print("Elements at indices 1, 3, 5, ...:", arr[1::2])

result = arr + 5
print("Array after adding 5:", result)
