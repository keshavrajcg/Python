# # Q1
# def repeat(msg,n):
#     if n==0:
#         return
    
#     print(msg)
#     return repeat(msg , n-1)
# msg = input("Enter a word :")
# n=int(input("How many times you need to print it : "))

# repeat(msg , n)

# # Q2
# def even(n,f=2):
#     if f>n:
#         return 
#     print(f)
#     return even(n, f+2)
    

# n=int(input("Enter a number upto even will be printed :"))
# (even(n))

# # Q3
# def sum(n, m=1):
#     if m > n:
#         return 0

#     return m + sum(n, m + 2)


# n = int(input("Enter a number: "))
# print(sum(n))

# # Q4
# def integer(num,tag):
#     if num==0:
#         return 0

#     count=0
#     if num % 10 == tag:
#         count+=1

#     return count + integer(num//10 , tag)
    
# print(integer(112232, 2))

# Q5
def multi(n):
    if n <10 :
        return n

    return n % 10 * multi(n//10)

print(multi(234))


# Q6
def first(n):
    if n < 10:
        return n

    return first(n // 10)
 
print(first(5837))


# Q7
# def target(numb, tar):
#     if numb == 0:
#         return False

#     flag = False

#     if numb % 10 == tar:
#         flag = True

#     if flag:
#         return True

#     return target(numb // 10, tar)


# print(target(4826, 8))


# another approach
def target(numb, tar):
    if numb == 0:
        return False

    if numb % 10 == tar:
        return True

    return target(numb // 10, tar)


print(target(4826, 8))


# Q8 ai
# def count_char(text, count=0):
#     if text == "":
#         return count

#     return count_char(text[1:], count + 1)


# text = input("Enter a string: ")
# print(count_char(text))

# def count_char(text, i=0):
#     try:
#         text[i]
#     except IndexError:
#         return 0

#     return 1 + count_char(text, i + 1)


# text = input("Enter a string: ")
# print(count_char(text))


# Q9
# def vowel(n):
#     if n == "":
#         return 0

#     count = 0
#     if n[0] in "aeiou":
#         count+1
#     return count

# print(vowel("education"))

# ai
# def vowel(n, i=0):
#     if i == len(n):
#         return 0

#     if n[i] in "aeiou":
#         return 1 + vowel(n, i + 1)

#     return vowel(n, i + 1)


# print(vowel("education"))2


# Q10
def palindrome(word):

    def check(word, start, end):
        if start >= end:
            return True

        if word[start] != word[end]:
            return False

        return check(word, start + 1, end - 1)

    return check(word, 0, len(word) - 1)


word = input("Enter a word: ")
print(palindrome(word))

# ai
def palindrome(word, start=0, end=None):

    if end is None:
        end = len(word) - 1

    if start >= end:
        return True

    if word[start] != word[end]:
        return False

    return palindrome(word, start + 1, end - 1)


word = input("Enter a word: ")
print(palindrome(word))