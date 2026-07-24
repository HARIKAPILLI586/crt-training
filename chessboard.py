def generate_chessboard(n):
    # Loop through each row
    for i in range(n):
        row = ""
        # Loop through each column in the current row
        for j in range(n):
            # Alternating pattern based on the sum of indices
            if (i + j) % 2 == 0:
                row += "X"
            else:
                row += "O"
        print(row)

# Accept integer input from the user
try:
    N = int(input("Enter an integer N: "))
    if N <= 0:
        print("Please enter a positive integer.")
    else:
        generate_chessboard(N)
except ValueError:
    print("Invalid input. Please enter a valid integer.")