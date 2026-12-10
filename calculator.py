def add(a, b):
  """Returns the sum of two numbers."""
  return a + b

def subtract(a, b):
  """Returns the difference of two numbers."""
  return a - b

def multiply(a, b):
  """Returns the product of two numbers."""
  return a * b

def divide(a, b):
  """Returns the quotient of two numbers, or None if dividing by zero."""
  if b == 0:
    return None
  return a / b

def main():
  while True:
    print("\n--- Simple Calculator ---")
    print("1 - Add")
    print("2 - Subtract")
    print("3 - Multiply")
    print("4 - Divide")
    print("5 - Exit")

    choice = input("Enter your choice (1-5): ").strip()

    if choice == "5":
      print("Exiting calculator. Goodbye!")
      break

    if choice in ("1", "2", "3", "4"):
      num1 = float(input("Enter first number: "))
      num2 = float(input("Enter second number: "))

      if choice == "1":
        print(f"Result: {num1} + {num2} = {add(num1, num2)}")
      elif choice == "2":
        print(f"Result: {num1} - {num2} = {subtract(num1, num2)}")
      elif choice == "3":
        print(f"Result: {num1} * {num2} = {multiply(num1, num2)}")
      elif choice == "4":
        result = divide(num1, num2)
        if result is None:
          print("Error: Division by zero is not allowed.")
        else:
          print(f"Result: {num1} / {num2} = {result:.4f}")
    else:
      print("Invalid choice! Please select a number between 1 and 5.")

if __name__ == "__main__":
  main()
