import sys

sys.setrecursionlimit(2000)

class Student:
    def __init__(self, last_name, first_name, class_str, dob):
        self.last_name = last_name
        self.first_name = first_name
        self.class_str = class_str
        self.dob = dob
        self.class_num = int(class_str[:-1])
        self.class_letter = class_str[-1]

def is_less(a, b):
    if a.class_num != b.class_num:
        return a.class_num < b.class_num
    if a.class_letter != b.class_letter:
        return a.class_letter < b.class_letter
    return a.last_name < b.last_name

def quick_sort(arr, low, high):
    if low < high:
        pivot = arr[low + (high - low) // 2]
        i = low
        j = high
        
        while i <= j:
            while is_less(arr[i], pivot):
                i += 1
            while is_less(pivot, arr[j]):
                j -= 1
            if i <= j:
                arr[i], arr[j] = arr[j], arr[i]
                i += 1
                j -= 1
                
        if low < j:
            quick_sort(arr, low, j)
        if i < high:
            quick_sort(arr, i, high)

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
        
    n = int(input_data[0])
    students = []
    
    idx = 1
    for _ in range(n):
        last_name = input_data[idx]
        first_name = input_data[idx+1]
        class_str = input_data[idx+2]
        dob = input_data[idx+3]
        students.append(Student(last_name, first_name, class_str, dob))
        idx += 4
        
    if n > 0:
        quick_sort(students, 0, n - 1)
        
    for s in students:
        print(f"{s.class_str} {s.last_name} {s.first_name} {s.dob}")

if __name__ == '__main__':
    solve()