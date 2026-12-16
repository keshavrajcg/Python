# Q1
numbers = (1,2,3,4,5)
print(numbers)

# Q2
info = ("Keshav" , 20 , "Amsterdam")
print(info[0], info[1], info[2] )

# Q3
fruits = ("Banana","Mango","Lichi","Guava","Apple","Orange","Mauosmi")
print(fruits[0])
print(fruits[4])
print(fruits[-1])

# Q4
numbers = (1,2,3,4,5,6,7,8,9,10)
print(numbers[2:6])

# Q5
reverse = (1,2,3,4,5)
print(reverse[::-1])

# Q6
contcatinate = (1,2,3) + (1,2,3)
print(contcatinate)

# Q7
repeat = (1,2,3)*3
print(repeat)

# Q8
check = (12,3,4,60,50,11,2)
print(50 in check)

# Q9
cont = (1,2,3,4,5,6,7,8,9,10)
print(cont.count(10))

# Q10
value = (1,3,4,63,1203)
print(min(value))
print(max(value))
print(sum(value))

# Q11
loop = (10,20,30,40,50)
for i in loop:
    print(i)

# Q12
tuple = (1,)
print(type(tuple))

# Q13
n = 1234
# print(tuple(n))  TypeError because tuple object isn't callable

# Q14
name , age , marks = ("Person1", "Age1","Marks1")
print(name,age,marks)

# Q15
a = (1,2)
b = (9,8)
a,b = b,a
print(a,b)