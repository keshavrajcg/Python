#Q1
numbers = {4, 2, 4, 7}
print(numbers)

#Q2
numbers = {1, 3, 5, 7}
value = 5
print(value in numbers)

#Q3
numbers = {2, 4, 6}
value = 8
numbers.add(value)
print(numbers)

#Q4
numbers = {10, 20, 30, 40}
value = 20
numbers.remove(value)
print(numbers)

#Q5
colors = {"red", "blue", "red", "green", "blue"}
print(len(colors))

#Q6
set1 = {1, 2, 3}
set2 = {3, 4, 5}
print(set1.union(set2))

#Q7
set1 = {2, 4, 6, 8}
set2 = {1, 2, 3, 4}
print(set1.intersection(set2))

#Q8
set1 = {1, 2, 3, 4}
set2 = {3, 4, 5}
print(set1.difference(set2))

#Q9
set1 = {1, 2, 3, 4}
set2 = {3, 4, 5, 6}
print(set1.symmetric_difference(set2))

#Q10
numbers = {5, 10, 15, 20}
values = [10, 25]

for i in values:
    numbers.discard(i)

print(numbers)

#Q11
set1 = {101, 102, 103, 104, 105}
set2 = {103, 104, 105, 106}
print(len(set1.intersection(set2)))

#Q12
set1 = {1, 2, 3, 4}
set2 = {3, 4, 5, 6}

print(set1.difference(set2))
print(set2.difference(set1))

#Q13
group1 = {"Asha", "Ben", "Dev"}
group2 = {"Ben", "Cara", "Dev", "Eli"}
print(len(group1.union(group2)))

#Q14
required = {"Python", "SQL", "Git"}
candidate = {"Python", "Git", "HTML"}
print(required.difference(candidate))

#Q15
set1 = {1, 2, 3, 4}
set2 = {2, 3, 5}
set3 = {3, 4, 6}

result = (set1.intersection(set2).difference(set3)).union(set1.intersection(set3).difference(set2)).union(set2.intersection(set3).difference(set1))

print(result)