# # Q1
# def even(n):
#     if n < 10:
#         return 0
#     n=n//10
#     return n%10 + even(n//10)

# print(even(832701))

# # Q2

# # def reverse(n):
# #     if n < 10:
# #         return n

# #     print(n%10) 
# #     print(reverse(n//10))
# #     return reverse(n//10)
# # print(reverse(21))

# def reverse(n, result=0):
#     if n == 0:
#         return result

#     result = result * 10 + n % 10

#     return reverse(n // 10, result)


# print(reverse(4827))  # 7284
# print(reverse(21))    # 12
# print(reverse(5))     # 5

# Q1
def sum(n):
    if n < 10:
        return n
    n = n//10
    return n%10 + sum(n//10)

print(sum(583246))


# Q2
def reverse(n):
    if n==10:
        return n
    return reverse(n%10, end="")
print(reverse(4827))




#Q3 ai

def palindrome(word, start=0, end=None):
    if end is None:
        end = len(word) - 1

    if start >= end:
        return True

    if word[start] != word[end]:
        return False

    return palindrome(word, start + 1, end - 1)


print(palindrome("level"))


#Q4 ai

def count_char(word, ch):
    if word == "":
        return 0

    if word[0] == ch:
        return 1 + count_char(word[1:], ch)

    return count_char(word[1:], ch)


print(count_char("programming", "m"))


#Q5 

def gcd(a, b):
    if b == 0:
        return a

    return gcd(b, a % b)


print(gcd(48, 18))

