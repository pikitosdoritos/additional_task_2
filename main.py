# ============================================
# ТВОРЧЕ ЗАВДАННЯ 2
# Пошук елемента у відсортованій матриці
# ============================================

import numpy as np

# --------------------------------------------
# Вхідна матриця (відсортована по рядках і стовпцях)
# --------------------------------------------
matrix = [
    [15, 20, 40, 85],
    [20, 35, 80, 95],
    [30, 55, 95, 105],
    [40, 80, 100, 120]
]

# 🔽 МІНЯЙ ТУТ ДЛЯ ТЕСТУ
target = 83
# target = 83  # для перевірки "нема елемента"


# --------------------------------------------
# 1. Оптимальний пошук (O(M+N))
# --------------------------------------------
def search_matrix(matrix, target):
    rows = len(matrix)
    cols = len(matrix[0])

    i = 0
    j = cols - 1

    positions = []

    while i < rows and j >= 0:
        current = matrix[i][j]

        if current == target:
            positions.append((i, j))
            j -= 1  # шукаємо дублікати
        elif current > target:
            j -= 1
        else:
            i += 1

    return positions


# --------------------------------------------
# 2. Пошук найближчого елемента
# --------------------------------------------
def closest_element(matrix, target):
    rows = len(matrix)
    cols = len(matrix[0])

    i = 0
    j = cols - 1

    closest = matrix[0][0]
    pos = (0, 0)

    while i < rows and j >= 0:
        current = matrix[i][j]

        if abs(current - target) < abs(closest - target):
            closest = current
            pos = (i, j)

        if current == target:
            return (i, j)

        elif current > target:
            j -= 1
        else:
            i += 1

    return pos


# --------------------------------------------
# 3. Бінарний пошук у рядку
# --------------------------------------------
def binary_search_row(row, target):
    left, right = 0, len(row) - 1

    while left <= right:
        mid = (left + right) // 2

        if row[mid] == target:
            return mid
        elif row[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return None


# --------------------------------------------
# 4. Бінарний пошук по всій матриці
# --------------------------------------------
def search_binary(matrix, target):
    result = []

    for i, row in enumerate(matrix):
        j = binary_search_row(row, target)
        if j is not None:
            result.append((i, j))

    return result


# --------------------------------------------
# 5. NumPy варіант
# --------------------------------------------
def numpy_search(matrix, target):
    arr = np.array(matrix)

    indices = np.argwhere(arr == target)

    if len(indices) > 0:
        return indices.tolist()

    # якщо нема → шукаємо найближчий
    diff = np.abs(arr - target)
    min_idx = np.unravel_index(np.argmin(diff), arr.shape)

    return (int(min_idx[0]), int(min_idx[1]))


# ============================================
# ВИВІД РЕЗУЛЬТАТІВ
# ============================================

print("=== ВХІДНА МАТРИЦЯ ===")
for row in matrix:
    print(row)

print("\nШуканий елемент:", target)


# --- Оптимальний пошук ---
result = search_matrix(matrix, target)

print("\n[Оптимальний пошук]")
if result:
    print("Елемент знайдено за індексами:", result)
    for (i, j) in result:
        print(f"Значення matrix[{i}][{j}] = {matrix[i][j]}")
else:
    print("Елемент не знайдено.")
    pos = closest_element(matrix, target)
    print("Найближчий елемент за індексом:", pos)
    print(f"Значення = {matrix[pos[0]][pos[1]]}")


# --- Бінарний пошук ---
binary_result = search_binary(matrix, target)

print("\n[Бінарний пошук]")
if binary_result:
    print("Елемент знайдено за індексами:", binary_result)
    for (i, j) in binary_result:
        print(f"Значення matrix[{i}][{j}] = {matrix[i][j]}")
else:
    print("Елемент не знайдено (бінарний пошук)")


# --- NumPy ---
numpy_result = numpy_search(matrix, target)

print("\n[NumPy пошук]")
if isinstance(numpy_result, list):
    print("Елемент знайдено за індексами:", numpy_result)
    for (i, j) in numpy_result:
        print(f"Значення matrix[{i}][{j}] = {matrix[i][j]}")
else:
    print("Елемент не знайдено.")
    print("Найближчий елемент за індексом:", numpy_result)
    print(f"Значення = {matrix[numpy_result[0]][numpy_result[1]]}")