#create your own  function to say hello to user
def hello(to= "World"):
    print("hello,", to )

#call function hello to say hello to world if there's no specific argument
hello()

#name assumes to be to in function hello
name = input("What is your name? ")
hello(name)

