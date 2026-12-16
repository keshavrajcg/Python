#Q1
numbers = [12, 7, 19, 4, 25]
print("First:", numbers[0])
print("Last:", numbers[-1])

#Q2
colors = ["red", "blue", "green", "yellow"]
print(colors[2])

#Q3
foods = ["bread", "rice", "pasta", "soup", "salad"]
print(foods[-2])

#Q4
scores = [60, 75, 80, 90]
scores[1] = 85
print(scores)

#Q5
numbers = [3, 6, 9, 12, 15, 18]
print(numbers[0:3])   # or [:3]

#Q6
letters = ["a", "b", "c", "d", "e"]
print(letters[2:])    # or [2:5]

#Q7
numbers = [2, 4, 6, 8, 10, 12, 14]
print(numbers[::2])    #or [0:8:2]

#Q8
letters = ["p", "y", "t", "h", "o"]
print(letters[::-1])

#Q9
numbers = [5, 10, 15]
numbers.append(20)
print(numbers)

#Q10
list1 = [1, 2, 3]
list2 = [4, 5]
list1.extend(list2)
print(list1)

#Q11
numbers = [4, 2, 4, 7, 4, 9]
print(numbers.count(4))

#Q12
numbers = [8, 3, 10, 1, 6]
numbers.sort()
print(numbers)

#Q13
matrix = [
    [11, 12, 13],
    [21, 22, 23]
]
print(matrix[1][0])


#Q14
matrix = [
    [1,2,3],
    [4,5,6]
]
for i in range(len(matrix)):
    total=0
    for j in range(len(matrix[i])):
        total+=matrix[i][j]
    print(total)


# Q15
matrix1 = [
    [1,2],
    [3,4]
]
matrix2 = [
    [5,6],
    [7,8]
]
for i in range(len(matrix1)):
    for j in range(len(matrix1[i])):
        print(matrix1[i][j]+matrix2[i][j], end=" ")
    print()

        
# #Q14
# matrix = [
#     [1, 2, 3],
#     [4, 5, 6]
# ]

# for i in range(2):
#     total = 0
#     for j in range(3):
#         total += matrix[i][j]
#     print(total)

# #Q15
# matrix1 = [
#     [1, 2],
#     [3, 4]
# ]

# matrix2 = [
#     [5, 6],
#     [7, 8]
# ]

# for i in range(2):
#     for j in range(2):
#         print(matrix1[i][j] + matrix2[i][j], end=" ")
#     print()
