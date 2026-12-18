


def is_sum_s(sorted, x):
    sum = 0
    bottom = 0
    top = len(sorted) - 1
    while bottom < top:
        sum = sorted[bottom] + sorted[top]
        if sum == x:
            return True
        elif sum > x:
            top -= 1
        elif sum < x:
            bottom += 1
    return False

lst = [1, 2, 3, 4, 5, 6, 7, 8]
x = 15
print(is_sum_s(lst, x))


