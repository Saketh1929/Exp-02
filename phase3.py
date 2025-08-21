import math
from cmath import sqrt as csqrt

def solve_quadratic(a, b, c):
    if a == 0:
        if b == 0:
            if c == 0:
                return "Infinite solutions."
            return "No solution."
        return f"Linear root: {-c/b:.2f}"
    d = b*b - 4*a*c
    if d > 0:
        r1 = (-b + math.sqrt(d)) / (2*a)
        r2 = (-b - math.sqrt(d)) / (2*a)
        return f"Two real roots: {r1:.2f} and {r2:.2f}"
    elif d == 0:
        r = -b / (2*a)
        return f"One real root: {r:.2f}"
    else:
        r1 = (-b + csqrt(d)) / (2*a)
        r2 = (-b - csqrt(d)) / (2*a)
        return f"Complex roots: {r1} and {r2}"

def main():
    print("Phase 3 - Added complex root support")
    a, b, c = 1, 2, 5
    print(f"Equation: {a}x^2 + {b}x + {c} = 0")
    print(solve_quadratic(a, b, c))

if __name__ == "__main__":
    main()
