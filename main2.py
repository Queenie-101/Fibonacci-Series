def fibonacci_series(n):
    a, b = 0, 1
    series = []
    for _ in range(n):
        series.append(a)
        a, b = b, a + b 
    return series
try:
    n = int(input("Enter the number of terms (n): "))
    if n <= 0:
        print("Please enter a positive integer.")
    else:
        print(f"Fibonacci series up to {n} terms:")
        print(fibonacci_series(n))
except ValueError:
    print("Invalid input! Please enter an integer.")