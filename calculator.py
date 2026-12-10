def add(numbers):
    if not numbers:
        return 0
    return sum(int(n) for n in numbers.split(","))