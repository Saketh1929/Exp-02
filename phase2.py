def solve_quadratic(a, b, c):
    if a == 0:
        if b == 0:
            return "Not a valid equation."
        return f"Linear root: {-c/b}"
    d = b*b - 4*a*c
    if d > 0:
        r1 = (-b + d**0.5) / (2*a)
        r2 = (-b - d**0.5) / (2*a)
        return f"Two real roots: {r1:.2f} and {r2:.2f}"
    elif d == 0:
        r = -b / (2*a)
        return f"One real root: {r:.2f}"
    else:
        return "Complex roots not handled yet."

def main():
    print("Phase 2 - Added Linear & invalid handling")
    a, b, c = 0, 2, -8
    print(f"Equation: {a}x^2 + {b}x + {c} = 0")
    print(solve_quadratic(a, b, c))

if __name__ == "__main__":
    main()
