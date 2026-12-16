# Q1
numbers = [1,2,3,4,5]
print(numbers[0],numbers[-1])

# Q2
names = ["Name1", "Name2", "Name3", "Name4","Name5"]
names[1]="Surname"
print(names)

# Q3
list = [1,23,4,5,6]
for i in range(len(list)):
    print(list[i],end=" ")
print()

# Q4
element = [13,4,5,3,5,3,7,8]
(element.append(00))
(element.insert(5,"Inx"))
(element.extend("hais"))
print(element)


# Q5
element = [1,23,4,5,6]
element.pop(-1)
print(element)
element.remove(1)
print(element)

# Q6
value = ["in","in","not" ]
print("in" in value)
print("Vanana" in value)

# Q7
manually = [1,2,3,4,5]
print(len(manually))

# Q8
ten = [1,2,3,4,5,6,7,8,9,10]
print(ten[0:5])

# Q9
second = ["second" , "first", "second", "first", "second"]
print(second[0::2])

# Q10
reverse = [1,2,3,4,5]
print(reverse[::-1])

# Q11
mat = [
    [1,2,3],
    [4,5,6],
    [7,8,9]    
]
print(mat[1])

# Q12
towd = [
    [1,3],
    [4,5]
]
for i in range(len(towd)):
    for j in range(len(towd[i])):
        print(towd)