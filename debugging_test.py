# 구구단 출력
def calculate_average(numbers):
    total = 0
    for num in numbers:
        total += num  # ← 여기에 브레이크포인트!
    average = total / len(numbers)
    return average

scores = [85, 90, 78, 92, 88]
result = calculate_average(scores)
print(f"평균: {result}")