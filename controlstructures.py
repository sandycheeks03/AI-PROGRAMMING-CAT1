number = int(input("Enter a number: "))

if number < 0:
    print("Invalid input – negative numbers not allowed.")

elif number % 2 == 0:
  print(f"The number {number} is even.") 
              
else:
  print(f"The number {number} is odd.") 