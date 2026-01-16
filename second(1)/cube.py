import sys

def cube_number(num):
    return num ** 3

if __name__ == "__main__":
    # Check if user provided an argument
    if len(sys.argv) != 2:
        print("Usage: python cube.py <number>")
        sys.exit(1)
    
    try:
        num = float(sys.argv[1])
        result = cube_number(num)
        print(f"The cube of {num} is {result}")
    except ValueError:
        print("Please provide a valid number.")
        sys.exit(1)
