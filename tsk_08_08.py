import sys

def merge(arr, left, mid, right):
    n1 = mid - left + 1
    n2 = right - mid

    L = arr[left:mid+1]
    R = arr[mid+1:right+1]

    i = 0
    j = 0
    k = left

    while i < n1 and j < n2:
        if L[i] <= R[j]:
            arr[k] = L[i]
            i += 1
        else:
            arr[k] = R[j]
            j += 1
        k += 1

    while i < n1:
        arr[k] = L[i]
        i += 1
        k += 1

    while j < n2:
        arr[k] = R[j]
        j += 1
        k += 1

def merge_sort(arr, left, right):
    if left < right:
        mid = left + (right - left) // 2
        merge_sort(arr, left, mid)
        merge_sort(arr, mid + 1, right)
        merge(arr, left, mid, right)

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
        
    n = int(input_data[0])
    times = []
    
    idx = 1
    for _ in range(n):
        h = int(input_data[idx])
        m = int(input_data[idx+1])
        s = int(input_data[idx+2])
        # Додаємо час як кортеж
        times.append((h, m, s))
        idx += 3
        
    if n > 0:
        merge_sort(times, 0, n - 1)
        
    for t in times:
        print(f"{t[0]} {t[1]} {t[2]}")

if __name__ == '__main__':
    solve()
