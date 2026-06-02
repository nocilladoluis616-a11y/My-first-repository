#ask user their name
name = input("What is your name? ")

#remove whitespace from str
name = name.strip()

#capitalize first letter of name for first letter
name = name.capitalize()

#capitalize first letter of name for all letters
name = name.title()

#chain functions together  (my preferred style)
name = name.strip().capitalize().title()

#Shorter version of above code
name = input("What is your name? ").strip().capitalize().title()

#split name into first and last name
first, last = name.split(' ')


#say hello to user
print(f'Hello, {last}')
