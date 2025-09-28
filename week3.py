# 알고리즘 문제 해결반 3주차 (6번 문제)

# 01-정렬 함수 정의


def selectionSort(arr, descbool=True):  # 추후 함수 재활용을 위한 descbool 추가
    if descbool == True:
        for i in range(len(arr) - 1):
            min_idx = i
            for j in range(i + 1, len(arr)):
                if arr[j] > arr[min_idx]:
                    min_idx = j
            arr[i], arr[min_idx] = arr[min_idx], arr[i]

    else:
        for i in range(len(arr) - 1):
            min_idx = i
            for j in range(i + 1, len(arr)):
                if arr[j] < arr[min_idx]:
                    min_idx = j
            arr[i], arr[min_idx] = arr[min_idx], arr[i]


def bubbleSort(arr):
    for i in range(len(arr) - 1, 0, -1):
        for j in range(i):
            if arr[j] < arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]


def insertionSort(arr):
    for end in range(1, len(arr)):
        for i in range(end, 0, -1):
            if arr[i - 1] < arr[i]:
                arr[i - 1], arr[i] = arr[i], arr[i - 1]


# 06
# 큰 수를 세 번 다음으로 큰 수를 한 번 더하는 과정을 반복

n, m, k = map(int, input().split())
arr = list(map(int, input().split()))

selectionSort(arr, descbool=True)  # 1번 문제에서 정의한 함수 재활용
first = arr[0]
second = arr[1]

pattern_len = k + 1
pattern_sum = first * k + second

full_patterns = m // pattern_len
remain = m % pattern_len

result = full_patterns * pattern_sum + remain * first
print(result)
