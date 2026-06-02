#create my own calculator

#nest functions
x = float(input("What's x? "))
y = float(input("What's y? "))

# setting the perimeter for the number of digits after the decimal point
z = round(x / y, 5)

 #round your number to integer
print(f"{z:,}")


#Used def to create a function that squares a number
def main():
    p = int(input("What's p? "))
    print("p quared is", squared(p))

#alogorithim to square a number
def squared(n):
    return pow(n,2)

#call main function to run the program
main()