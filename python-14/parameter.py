#Q1
def welcome():
    print("Welcome to Python")

welcome()
welcome()
welcome()


#Q2
def greet(name):
    print("Hello", name)

greet("Keshav")


#Q3
def show_number(number):
    print(number)

show_number(25)


#Q4
def add(a, b):
    return a + b

print(add(10, 20))

def add(a,b):
    return(a+b)
print(add(1,2))



#Q5
def square(number):
    return number ** 2

print(square(5))


#Q6
def is_even(number):
    if number % 2 == 0:
        return True
    else:
        return False

print(is_even(8))
print(is_even(7))


#Q7
def get_full_name(first_name, last_name):
    return first_name + " " + last_name

print(get_full_name("Keshav", "Raj"))


#Q8 ai
def introduce(name, city="Pune"):
    print("My name is", name, "and I live in", city)

introduce("Keshav")
introduce("Keshav", "Ahmedabad")


#Q9
def subtract(a, b):
    return a - b

print(subtract(10, 5))
print(subtract(5, 10))


#Q10
def get_min_max(a, b):
   
    if a > b:
        return f"{a} is larger and {b} is smaller"
    elif a < b:
        return f"{b} is larger and {a} is smaller"
    else:
        return "Both numbers are equal"

print(get_min_max(10, 20))

print(get_min_max(10, 20))


#Q11
def calculate(a, b):
    return a + b, a - b, a * b, a / b

print(calculate(10, 5))


#Q12 ai
def count_digits(number):
    if number == 0:
        return 1
    count = 0
    while number > 0:
        number = number // 10
        count += 1
    return count

print(count_digits(12345))


#Q13
def classify_number(number):
    if number > 0:
        return "Positive"
    elif number < 0:
        return "Negative"
    else:
        return "Zero"

print(classify_number(10))
print(classify_number(-5))
print(classify_number(0))


#Q14
def calculate_total(price, quantity=1):
    return price * quantity

print(calculate_total(100))
print(calculate_total(100, 3))


#Q15 ai
def create_email(username, domain="example.com"):
    return username + "@" + domain

print(create_email("keshav"))
print(create_email("keshav", "gmail.com"))


#Q16 
# def format_name(first, last, uppercase=False):
#         if uppercase == True:
#             return (first+last).upper()
#         else:
#             pass

# print(format_name("Mohit" , "Raman" ,True))


# ai
def format_name(first, last, uppercase = False):
    name = first + " " + last
    if uppercase:
        return name.upper()
    return name

result = format_name("Mohit" , "Chauhan")
print(result)



#Q17
def percentage(marks, total = 100):
    per=marks/total*100
    return per 

print(percentage(90))



#Q18
def convert_minutes(minutes, seconds_per_minute=60):
    conversion = minutes*seconds_per_minute
    return conversion

mint = 3
final = convert_minutes(mint)
print(f'In {mint} minutes there are {final} seconds')


#Q19
def student_details(name,age , city):
    return name , age , city

print(student_details(age=20,city="Guj" , name = "Amit"))



#Q20
def bill(item , quantity = 1 , price = 180):
    return item , quantity , price

print(bill("Fan"))
print(bill("Car" , quantity=4 , price=70000000))



#Q21
# count = 0

# def analyze_number(number):
#     if number % 2 ==0:
#         return "even"
#     if count:
#         return count+=1


# print(analyze_number(845498))

# 

def analyze_number(number):
    # Find absolute value without abs()
    if number < 0:
        absolute = -number
    else:
        absolute = number

    # Check whether the number is even
    even = number % 2 == 0

    # Count digits
    count = 0
    temp = absolute

    if temp == 0:
        count = 1
    else:
        while temp > 0:
            count += 1
            temp //= 10

    return absolute, even, count

print(analyze_number(845498))



#Q22
def calculate_stats(a,b,c):
    if a<=b and a <= c:   
        smallest = f'Smallest is{a}' 
    elif b <= a and b<= c:
        smallest = f'smallest is{b}'
    elif c<=a and c<=b:
        smallest = f'smallest is{c}'
    if a>=b and a>=c:
        greatest= f'Greatest is{a}'
    elif b>=a and b>=c:
        greatest= f'greatest is {b}'
    elif c>=a and c>=b:
        greatest =f'greatest is{c}'
    return smallest, greatest ,a+b+c
print(calculate_stats(10,12,20))

# 
def calculate_stats(a,b,c):
    # if a>b>c or a>c>b:   
    return min(a,b,c), max(a,b,c), a+b+c
   
print(calculate_stats(10,12,20))


#Q23
def make_sentence(subject , verb , object):
    return subject+verb+object

sentence = make_sentence(verb=" is playing",object=" outside",subject="The boy")
print(sentence)


#Q24
def apply_discount(price,discount=0):
    discount= price*discount/100
    final_price = price - discount
    return final_price

print(apply_discount(100,10))
print(apply_discount(5000,25))


#Q25
def calculate_pay(hours, rate=200, bonus=0):
    return hours*rate+bonus

print(calculate_pay(rate=500,bonus=20,hours=8))