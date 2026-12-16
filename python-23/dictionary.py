# Q1
input = {"name":"Asha", "age":19}
print(input)

# Q2
location = {"name":"Ravi", "city":"Pune"}
print(location["city"])

# Q3
reassing = {'item': 'pen', 'price': 10}
reassing["price"] = 15
print(reassing)

# Q4
update = {"name":"Mina"}
update["course"]="Python"
print(update)

# Q5
rev = {'red': '#f00', 'green': '#0f0', 'blue': '#00f'}
rev.pop("green")
print(rev)

# Q6
subject = {'Math': 90, 'Science': 85, 'English': 88}
for i,j in subject.items():
    print(i,j)
for i in subject:
    print(i,subject[i])

# Q7
miss = {'name': 'Arun', 'age': 20}
key = "city"
if key in miss:
    print(miss['city'])
else:print("Unknown")
# or
print(miss.get(key,"Unknown"))

# Q8
dic = {'book': 120, 'pen': 15, 'bag': 500}
total = 0
for key in dic.values():
    total = total+key
print(total)
# second method 
total = sum(dic.values())
print(total)

# Q9
fir={'a': 1, 'b': 2}
sec={'b': 5, 'c': 3}
fir.update(sec)
print(fir)

# # Q10
# list_of_words = "apple pear apple mango pear apple"
# d = {}
# count=0
# for key in list_of_words:
#     d[key] = 


# Q10 ai
words = "apple pear apple mango pear apple".split()

dic = {}
for i in words:
    if i in dic:
        dic[i]+=1
    else: dic[i]=1    

print(dic)

# 
for i in words:
    dic[i] = dic.get(i, 0) + 1

print(dic)

for i in words:
    dic[i] = words.count(i)
print(dic)



# Q11
let = {'Asha': 82, 'Ravi': 95, 'Mina': 88}
highest = 0

for i,j in let.items():
    if j > highest:
        highest=j
print(max(let.keys()),end=" ")    
print(highest)


# ai
# Q11
dic = {'Asha': 82, 'Ravi': 95, 'Mina': 88}

highest = max(dic.values())

for key in dic:
    if dic[key] == highest:
        print(key, highest)

# Q12
report = {'Asha': {'Math': 90, 'Science': 85}, 'Ravi': {'Math': 78, 'Science': 92}}

name = "Ravi"
subject = "Science"
print(report[name][subject])

# ai 
dic = {'Asha': {'Math': 90, 'Science': 85}, 'Ravi': {'Math': 78, 'Science': 92}}

name = "Ravi"
subject = "Science"

for key in dic:
    if key == name:
        for i in dic[key]:
            if i == subject:
                print(dic[key][i])

# Q13
reverse = {'Asha': 101, 'Ravi': 102, 'Mina': 103}
d = {}
for key,value in reverse.items():
    d[value]=key    
print(d)

# Q14
beverage = {'tea': 40, 'coffee': 80, 'juice': 60, 'water': 20}
minimum = 59
for i,j in beverage.items():
    if j >= minimum:
        print(i)

# minimum = int(input("Enter a number :"))
# for i , j in beverage.items()

# Q15
employee = {'Sales': ['Asha', 'Ravi'], 'Tech': ['Mina', 'Ravi']}
d = {}
for i , j in employee.items():
    for name in j:
        if name not in d:
            d[name] = []
        d[name].append(i)
for i in sorted(d):
    print(i + ":" + ", ".join(d[i]))

