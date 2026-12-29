def second_highest(arr):
    if len(arr) < 2:
        return None  # Not enough elements for a second highest

    first = second = float('-inf')
    for num in arr:
        if num > first:
            second = first
            first = num
        elif first > num > second:
            second = num

    return second if second != float('-inf') else None

# Example usage
numbers = [10, 20, 4, 45, 99, 99]
result = second_highest(numbers)
print("Second highest number is:", result)