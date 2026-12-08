def binary_search(arr, target):
    position = -1
    start = 0
    end = len(arr) - 1
    while start <= end:
        mid = start + (end - start) // 2
        if arr[mid] == target:
            position = mid
            break
        elif arr[mid] < target:
            start = mid + 1
        else:
            end = mid - 1
    return position

# data는 10자리수에서 100자리수로 정렬된 데이터 10개
data = [1, 5, 9, 17, 43, 56, 78, 89, 92, 100] #정렬된 데이터
target = input("찾고자 하는 값을 입력하세요: ")
target = int(target) # 입력된 값을 정수로 변환
position = binary_search(data, target)
if position == -1:
    print("찾는 값이 없습니다.")