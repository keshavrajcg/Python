# Q1
add = lambda a,b: a+b 
print(add(5,6))

# Q2
square = lambda n: n*n
print(square(9))

# Q3
cube = lambda n: n*n*n
print(cube(3))

# Q4
number = lambda a : "Even" if a %10 == 0 else "Odd"
print(number(3))

# Q5
greater_number = lambda a,b : a if a > b else b
print(greater_number(45,50))

# Q6
temperature = lambda t: t*9/5 + 32
print(temperature(25))

# Q7
length = lambda l: len(l)
print(length("Hello"))

# Q8
up = lambda u: u.upper()
print(up("hello world"))

# Q9
last_chr = lambda ch: ch[-1]
print(last_chr("Coding"))

# Q10
discount = lambda d,discount: d - (d*discount/100)
print(discount(1000 , 10))




####################################################################
# Bonus


# Q1 re
add = lambda a,b: a+b 
print(add(11,-6))

# Q2
square = lambda n: n*n
print(square(7))

# Q3
cube = lambda n: n*n*n
print(cube(9))

# Q4
number = lambda a : "Even" if a %10 == 0 else "Odd"
print(number(31))

# Q5
greater_number = lambda a,b : a if a > b else b
print(greater_number(-2,-1))

# Q6
temperature = lambda t: t*9/5 + 32
print(temperature(273))

# Q7
length = lambda l: len(l)
print(length("Hello I'm Fine!"))

# Q8
up = lambda u: u.upper()
print(up("This is the bonus question's work"))

# Q9
last_chr = lambda ch: ch[-1]
print(last_chr("Doggy hut"))

# Q10
discount = lambda d,discount: d - (d*discount/100)
print(discount(200 , -10))
