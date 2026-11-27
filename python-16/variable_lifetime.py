def city():
    city = "Jessic"
    print(city)
city()

# Q2
school = "St.Xavir"
def read():
    print(school)
read()


# Q3
var = 1
if var >0:
    # print(var)
    var = 2
else:
    print(False)
print(var)


# Q4
for i in range(4):
    print("*")
variable = i 
print(variable)


# Q5
# scope is accesiblity whereas variable_lifetime is how long we can access it 


# Q6
# 200 100

# Q7
clicks = 0
def click():
    global clicks 
    clicks+=1
    print(clicks)
click()
click()

# Q8
# name = "Asha"
# def show():
#     print(name)
#     name = "Ravi"
# show()   didn't used nonlocal , unbound local error as print is written before assignment


# Q9
def out():
    value=1
    def inn():
        nonlocal value
        print(value)

    inn()
out()


# Q10
def list():
    l = [1,2,3]
    return l

data = list()

print(data)
data.append(4)
print(data)


# Q11
def outer():
    count=0

    def inner():
        nonlocal count
        count+=1
        return count
    return inner

counter = outer()

print(counter())
print(counter())


# Q12
x = 1
def outer ():
    x = 2

    def inner ():
        x = 3
        print(x)
    inner()
    print(x)

outer()
print(x)


# Q13
for i in range(3):
    print(i)

print(i)
num = [ i for i in range(5)]

print(i)
# A normal for loop in Python does not create a separate scope, so its loop variable remains accessible after the loop finishes. However, in Python 3, list comprehensions have their own scope, so their iteration variable does not overwrite a variable with the same name outside the comprehension.


# Q14
def outer ():
    name = "Sumit"

    def inner ():
        print(name)

    return inner 

result = outer()
result()


# Q15
list = [1,2,3]
str = "hello"
sum = 20
# AS they are built-in function

# 14
def out():
    no = 12
    def inside():
        print(no)

    return inside
output = out()
output()