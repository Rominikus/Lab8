import timeit

# 1. Рекурсивная
def power_rec(base, exp):
    if exp == 0: return 1
    return base * power_rec(base, exp - 1)

# 2. Итеративная (цикл)
def power_iter(base, exp):
    res = 1
    for _ in range(exp):
        res *= base
    return res

# 3. Встроенная
def power_builtin(base, exp):
    return base ** exp

# --- Замер производительности (2 в степени 100, 10000 запусков) ---
N = 100
runs = 10000

print(f"Рекурсия:   {timeit.timeit(lambda: power_rec(2, N), number=runs):.5f} сек")
print(f"Цикл:       {timeit.timeit(lambda: power_iter(2, N), number=runs):.5f} сек")
print(f"Встроенная: {timeit.timeit(lambda: power_builtin(2, N), number=runs):.5f} сек")