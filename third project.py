import numpy as np

def get_matrix(name):
    print(f"\nEnter values for {name} (comma-separated rows, e.g. 1 2 3, 4 5 6):")
    try:
        rows = input().strip().split(',')
        matrix = [list(map(float, row.strip().split())) for row in rows]
        return np.array(matrix)
    except Exception as e:
        print("⚠️ Invalid input. Please try again.")
        return get_matrix(name)

def display_matrix(matrix, label="Result"):
    print(f"\n📦 {label}:")
    print(np.array_str(matrix, precision=2, suppress_small=True))

def matrix_addition(A, B):
    return A + B

def matrix_subtraction(A, B):
    return A - B

def matrix_multiplication(A, B):
    return A @ B

def matrix_transpose(A):
    return A.T

def matrix_determinant(A):
    if A.shape[0] != A.shape[1]:
        return "❌ Determinant undefined for non-square matrices."
    return round(np.linalg.det(A), 2)

def main():
    print("🔢 Welcome to the Matrix Operations Tool!")
    A = get_matrix("Matrix A")
    B = get_matrix("Matrix B")

    while True:
        print("\n📋 Choose an operation:")
        print("1. Add A + B")
        print("2. Subtract A - B")
        print("3. Multiply A × B")
        print("4. Transpose A")
        print("5. Transpose B")
        print("6. Determinant of A")
        print("7. Determinant of B")
        print("8. Exit")

        choice = input("👉 Enter your choice (1-8): ").strip()

        try:
            if choice == '1':
                display_matrix(matrix_addition(A, B), "A + B")
            elif choice == '2':
                display_matrix(matrix_subtraction(A, B), "A - B")
            elif choice == '3':
                display_matrix(matrix_multiplication(A, B), "A × B")
            elif choice == '4':
                display_matrix(matrix_transpose(A), "Transpose of A")
            elif choice == '5':
                display_matrix(matrix_transpose(B), "Transpose of B")
            elif choice == '6':
                print(f"\n📐 Determinant of A: {matrix_determinant(A)}")
            elif choice == '7':
                print(f"\n📐 Determinant of B: {matrix_determinant(B)}")
            elif choice == '8':
                print("👋 Exiting. Thanks for using the Matrix Operations Tool!")
                break
            else:
                print("⚠️ Invalid choice. Please select a number from 1 to 8.")
        except Exception as e:
            print(f"❌ Error: {e}")

if __name__ == "__main__":
    main()
