# Q1
def show(n):
    if n == 0:
        print("Stop")
        return

    print(n)
    show(n - 1)
    print(n)

show(2)
# output ;
# 2
# 1
# Stop
# 1
# 2


# Q2
def total(n):
    if n == 0:
        return 0

    return n + total(n - 1)
# as the condition is satisfied so it stops the recursion

# Q3
def count(n):
    if n == 0:
        return 5

    # count(n + 1)
    return count(n - 1)
    # print(n)

print(count(2))


# Q4
def answer(n):
    if n == 0:
        return 0

    return n + answer(n - 1)  # we're supposed to use return here as it is Recursive Case

print(answer(3))


# Q5
def countdown(n):
    if n == 0:
        return "Done!"

    print (n)
    return countdown(n-1)

print(countdown(3))


# Q6
def count_up(n):
    if n == 5:
        return

    print(n)
    count_up(n+1)

count_up(1)


# Q7
sum = 0
def sum_to(n):
    global sum
    if n == 0:
        return 0

    sum+=n
    sum_to(n-1)
    return sum
print(sum_to(5))
print(sum_to(0))


# Q8
def factorial(n):
    if n  == 0:
        return 1
    return n * factorial(n-1)

print(factorial(4))


# Q9 *
def digit_sum(n):
    if n < 10:
        return n 
    return n %10 + digit_sum(n//10)

print(digit_sum(583))
print(digit_sum(7))
print(digit_sum(0))


# Q10
# def power(base,exponent):
#     if base == 0 :
#         return 1

#     return base ** exponent

# print(power(2,5))
# print(power(9,0))
# print(power(3,1))


def power(base,exponent):
    
    if exponent == 0 :
        return 1
    
    
    
    return base *power(base, exponent-1 )

print(power(2,5))
print(power(9,0))
print(power(3,1))


# Q11
# def count_digits(n):
#     if n < 10:
#         return 1

#     return 1 + count_digits(n // 10)

# print(count_digits(583))  # 3
# print(count_digits(7))    # 1
# print(count_digits(0))    # 1

# count = 0

# def reverse_number(n):
#     global count

#     if n < 10:
#         count += 1
#         return n

#     count += 1
#     return int(str(n % 10) + str(reverse_number(n // 10)))


# print(reverse_number(583))
# print(count)

# Q11 re

def count_digit(n):
    if n < 10:
        return 1
    
    return 1 + count_digit(n//10)
    

print(count_digit(6))
print(count_digit(103))



# Q12
# text = input("Enter a wo")
# def reverse_text(text):
#     if text :
#         return 1 

#     return (str(n%10) + str(reverse_text(n//10)))
# print(reverse_text("cat"))
    
def reverse_text(text):
    if text == "":
        return ""

    return reverse_text(text[1:]) + text[0]


print(reverse_text("cat"))
print(reverse_text("a"))
print(reverse_text(""))

# another logic
def reverse(n):
    if len(n)<=1:
        return n
    return n[-1] + reverse(n[:-1])

print(reverse("cat"))
print(reverse("ba"))
print(reverse(""))


# Q13
def fibonacci(n):
    if n == 0:
        return 0
    if n==1:
        return 1
    return fibonacci(n-1) + fibonacci(n-2)

print(fibonacci(1))
print(fibonacci(0))
print(fibonacci(6))


# Q14
def max_digit(n):
    if n < 10:
        return n
    a=n%10 
    b=max_digit(n//10)
    if a > b:
        return a 
    else: 
        return b
    

print(max_digit(4719))
print(max_digit(555))   # 5
print(max_digit(0)) 


# Q15
def mystery(n):
    if n <= 1:
        return n

    return mystery(n - 1) + mystery(n - 2)
print(mystery(6))

# firstly the return will remove one digit form the input and then add it to the same number which is deducted by 2


# Q16
# def factorial(n):
#     if n == 0:
#         return 0

#     return n * factorial(n - 1)

def factorial(n):
    if n == 0:
        return 1

    return n * factorial(n - 1)

print(factorial(0))


# Q17
# def stop_at_zero(n):
#     if n == 0:
#         return

#     stop_at_zero(n)

def stop_at_zero(n):
    if n == -1:
        return 

    print(n)
    stop_at_zero(n-1)
    

stop_at_zero(5)


# Q18
# The recursion will give limit RecursionError as Python has a limit on the recursion depth such a large execution,
# As loops don't create multiple nested function calls it can be a better choice

# Revisited questions ;

# Q5
def countdown(n):
    if n==0:
        return "Done!"

    print(n)
    return countdown(n-1)

print(countdown(3))

# Q6
def count_up(n):
    if n == 0:
        return 

    count_up(n-1)
    print(n)

count_up(4)

# Q7
def sum_to(n):
    if n == 0:
        return n

    return n + sum_to(n-1)

print(sum_to(5))

# Q8
def facto(n):
    if n==0:
        return 1

    return n * facto(n-1)

print(facto(4))

# Q9
def digit_sum(n):
    if n==0:
        return n

    return n%10 + digit_sum(n//10)
print(digit_sum(583))
print(digit_sum(0))

# Q10
def power(base, exponent):
    if exponent == 0:
        return 1

    return base * power(base, exponent-1)

print(power(2,5))
print(power(9,0))

# Q11
def count_digits(n):
    if n < 10:
        return 1

    
    return 1+ count_digits(n//10)
    
print(count_digits(0))
print(count_digits(5382))

# Q12
def reverse_text(n):
    if n == "":
        return ""

    return reverse_text(n[1:]) + n[0]

print(reverse_text("cat"))

# Q13
def fibonacci(n):
    if n == 0:
        return 0
    if n==1:
        return 1
    
    return fibonacci(n-1) + fibonacci(n-2)

print(fibonacci(6))
print(fibonacci(0))
print(fibonacci(1))

# Q14
def max_digit(n):
    if n ==0:
        return 0

    a=n%10
    b= max_digit(n//10)

    if a>b:
        return a
    else:return b
     
print(max_digit(555))
print(max_digit(4729))
print(max_digit(0))

