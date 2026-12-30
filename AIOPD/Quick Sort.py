def q_sort(arr):
    if len(arr) <= 1:
        return arr

    p = arr[len(arr) // 2]

    l = [x for x in arr if x < p]
    m = [x for x in arr if x == p]
    r = [x for x in arr if x > p]

    return q_sort(l) + m + q_sort(r)

arr = list(map(int, input("enter your numberse here").split()))
print(q_sort(arr))

