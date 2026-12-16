# #Q1
# for i in range(1,4):
#     for j in range(1,4):
#         print(i,j)


# #Q2
# for i in range(1,4):
#     for j in range(i,4):
#         print( i , f"x" , j ,"=" , i*j)


# #Q3
# for i in range(3):
#     for j in range(4):
#         print("*" ,end="")
#     print()


# #Q4
# for row in range(2):
#     for col in range(3):
#         print(f"({row},{col})" , end=" ")
#     print()



# #Q5
# n=int(input("Enter a number :"))

# for i in range(1,n+1):
#     for j in range(n):
#         print(i , end="")
#     print()



# #Q6
# N = int(input("Enter a number :"))
# for i in range(1,N+1):
#     for j in range(1,N+1):
#         print(j,end="")
#     print()



# #Q7
# input = int(input("Enter a number :"))

# for i in range(1,input+1):
#     for j in range(1,i+1):
#         print(j,end="")
#     print()


# #Q8
# n = int(input("Enter a number :"))

# for i in range(n,0,-1):
#     for j in range(1,i+1):
#         print(j , end="")
#     print()


# #Q9
# rows = int(input("Enter number of rows :"))
# columns = int(input("Enter number of columns :"))

# for i in range(rows):
#     for j in range (columns):
#         print("*" , end="")
#     print()


# #Q10
# N = int(input("Enter a number :"))

# for i in range(N):
#     for j in range(N-2):
#         print("01", end="")
#     print()
# #This method will neglect the inputs which are <=2 .


# #ai method
# for i in range(N):
#     for j in range(N):
#         print(j%2 , end="")   ## or we can use print("01"[j%2] , end ="")
#     print()



# #Q11
# for rows in range(3):
#     for columns in range(1,7):
#         if columns%2==0:
#             print(columns , end=" ")
#     print()



# #Q12
# N = int(input("Enter a number :"))

# for i in range(1,N):
#     for j in range(1, N+1):
#         if j % 2 !=0 :
#             print(j , end=" ")
#     print()



# #Q13
# for i in range(1,4):
#     for j in range(1,4+1):
#         n = i+j
#         if n % 2==0:
#             print("E", end=" ")
#         else:
#             print("O", end=" ")

#     print()


# #Q14
# for i in range(1,5):
#     for j in range(1,5):
#         if i==j:
#             print("Same" ,end=" ")
#         else:
#             print("Different" , end=" ")

#     print()


# #Q15
# N = int(input("Enter a number :"))

# for i in range(1,N+1):
#     for j in range(1,N+1):
#         if j == i:
#             print("1"  , end=" ")
#         else:
#             print("0" ,end=" ")
#     print()


# #Q16
# for i in range(1,5+1):
#     for j in range(1,5+1):
#         if i%j==0:
#             print("X" , end=" ")
#         else:
#             print("-" , end=" ")
#     print()


# #Q17
# N = int(input("Enter a number :"))

# for i in range(1,N+1):
#     for j in range(1,N+1):
#         if j%i == 0:
#             print(j ,end=" ")
#     print()


# #Q18
# N = int(input("Enter a number :"))

# for i in range(1,N+1):
#     for j in range(1,N+1):
#         if i+j > N:
#             print(i,j)
    

# #Q19
# N = int(input("Enter a number :"))

# for i in range(1,N+1):
#     for j in range(1,N+1):
#         if (i==1 and j==2) or (i==2) or (i==3 and j ==2):
#             print(i,j, i*j)
    
# ##

# N = int(input("Enter a number: "))

# for i in range(1, N + 1):
#     for j in range(1, N + 1):
#         if (i == 1 and j == 2) or (i == 2) or (i == 3 and j == 2):
#             print(i, j, i * j)


# #Q20
# n = int(input("Enter a number :"))
# for i in  range(1,n+1):
#     for j in range(1,n+1):
#         if (i==j):
#             print("SPEICAL", end=" ")
#         elif i+j == n+1:
#             print("PAIR")
#         else:
#             print("NORMAL")
# print()


# Q21
cat = "CAT"
for i in cat:
    for j in i:
        print(j*3 , end=" ")
    print()


# Q22
word = "AB"
for i in word:
    for j in range(3):
        print(i,j)


# Q23
chr = "AB"
for i in chr:
    for j in chr:
        if i==j:
            print(i+" Same "+j)
        if i!=j:
            print(i +" NOt same "+ j )
        