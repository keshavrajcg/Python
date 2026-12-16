# Q1
# file = open("student.txt", "w", encoding="utf-8")
# print(file.write("Rahuk is here"))
# # print(file.read())

# # Q2
# file = open("student.txt", "r", encoding="utf-8")
# print(file.read())
# file.close()

# Q3
file = open("student.txt", "r", encoding="utf-8")
# print(file.readline().strip())   - .strip() removes the newline and extra spaces.
# - print() adds its own newline automatically.

print(file.readline(),end="")
print(file.readline(), end="")
# file.close() 

# Q4
print(file.readlines())
file.close()

# Q5
file = open("stdn.txt", "a", encoding="utf-8")
print(file.write("Student 3"))
file.close()


# Q6
file = open("notes.txt", "r", encoding="utf-8")
# count = 0
# for i in file :
#     count+=1
# print("Total lines = ", count)

###
# lines = file.readlines()
# print(len(lines)) 
# file.close()

# Q7
word = file.read()
text = word.split()
print(len(text))
file.close()

# Q8
file = open("marks.txt", "r", encoding="utf-8")
mark = 0
total = 0
for i in file:
    if i.strip() != "":
        marks = int(i)
        total+=marks
        mark+=1

print("total " ,total)
print("avg ",total/mark)


# Q9
with open("source.txt" , "r", encoding= "utf-8") as file:
    copy = file.read()

with open("destination.txt", "w", encoding="utf-8") as file:
    copy = file.write(copy)


# Q10
file = open("../python-24/data/marks.txt", "r")
data = file.read()
print(data)
file.close()


# Q11
with open("numbers.txt", "r", encoding="utf-8") as file:
    num = file.readlines()
with open ("even.txt","w",encoding="utf-8") as even:
    with open("odd.txt", "w") as odd:
        for i in num:
            if i.strip() != "":
                n = int(i)
                if n % 2== 0:
                    even.write(str(n) + "\n")
                else:
                    odd.write(str(n)+ "\n")


# Q12
with open ("raw.txt", "r", encoding="utf-8") as file:
    fix = file.readlines()
with open ("clean.txt", "w", encoding="utf-8") as cleaned:
    for i in fix:
        if i.strip() != "":
            cleaned.write(i)


# Q13
# file = open("message.txt", "r", encoding="utf-8")
# count = 0
# for i in file:
#     count+=1
# print(count)

file = open("message.txt", "r", encoding="utf-8")
store = file.read()
file.close()
word = "python"
count = 0
for i in store.split():
    if i.lower() == word.lower():
        count+=1
print("Occurrences :", count)


# Q14 ai help
file = open("student_report.txt", "r", encoding="utf-8")
file.read()

with open("result.txt", "w", encoding="utf-8") as final:
    for i in file:
        if i.strip() != "":
            content = i.split()
            name = content[0]
            marks = int(content[1])
            if marks>=40:
                final.write(name + " Pass\n")
            else:
                final.write(name+ " Fail\n")
file.close()


# Q15 ai help
file = open("diary.txt", "a")
file.close()

file = open("diary.txt", "r")
data = file.read()
file.close()

message = "Day 2: Learned file handling"

file = open("diary.txt", "a")

if data != "" and not data.endswith("\n"):
    file.write("\n")

file.write(message)
file.close()