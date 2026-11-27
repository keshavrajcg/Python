# Q1
def even(n):
    if n < 10:
        return 0
    n=n//10
    return n%10 + even(n//10)

print(even(832701))

# Q2

# def reverse(n):
#     if n < 10:
#         return n

#     print(n%10) 
#     print(reverse(n//10))
#     return reverse(n//10)
# print(reverse(21))

def reverse(n, result=0):
    if n == 0:
        return result

    result = result * 10 + n % 10

    return reverse(n // 10, result)


print(reverse(4827))  # 7284
print(reverse(21))    # 12
print(reverse(5))     # 5