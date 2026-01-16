import sys

if len(sys.argv) != 2:
    print("Usage: python temp_convert.py <temperature_in_celsius>")
    sys.exit(1)

try:
    celsius = float(sys.argv[1])
    fahrenheit = (celsius * 9 / 5) + 32
    print(f"Celsius: {celsius}")
    print(f"Fahrenheit: {fahrenheit}")
except ValueError:
    print("Please provide a valid number.")
