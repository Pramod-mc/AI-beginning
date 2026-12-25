#numeric
height=7
print(height);
print(type(height))

#str
height="hello monu"
print(type(height))
print(height+"10")
print(height.count("h"))


#complex
height = 2 + 3j
print(height)
print(type(height))

#bool
print(10<=20)

#list
names = ["Pramod", "Rahul", "Kiran", "Ravi"]

print(names[0])
print(type(names))

numbers = [10, 20, 30]

numbers.append(40)
print(numbers)

numbers.insert(1, 15)
print(numbers)

numbers.remove(20)
print(numbers)

numbers.pop()
print(numbers)

numbers.sort()
print(numbers)

numbers.reverse()
print(numbers)

# 1. Ordered – maintains insertion order.
# 2. Mutable – you can modify elements.
# 3. Allows duplicate values.
# 4. Supports different data types.

#touple

colors = ("red", "green", "blue")

print(colors)
print(type(colors))
numbers = (10, 20, 30, 20)

print(numbers.count(20))
print(numbers.index(30))

#Dictionary (dict)
student = {
    "name": "Pramod",
    "age": 23,
    "city": "Mandya",
    "course": "Python"
}

print(student)
print(type(student))
print(student["name"])
print(student["age"])
print(student.get("name"))
student["email"] = "pramod@gmail.com"

print(student.items())
student.update({"age":10})
print(student)
student["year"]=student.pop("age")
print(student)

# Method	Purpose
# keys()	Returns all keys
# values()	Returns all values
# items()	Returns key-value pairs
# get()	Safely accesses a value
# update()	Updates dictionary
# pop()	Removes a key
# clear()	Removes all elements

# Set (set)

numbers = {10, 20, 30, 10, 20}

print(numbers)

# Characteristics
# - Unordered
# - Mutable
# - Does not allow duplicates
# - Does not support indexing

numbers = {10, 20, 30}

numbers.add(40)
print(numbers)

numbers.remove(20)
print(numbers)

numbers.discard(100)
print(numbers)

a = {1, 2, 3, 4}
b = {3, 4, 5, 6}
print(a.union(b))
print(a.intersection(b))
print(a.difference(b))

# Range (range)

numbers = range(1, 6)

print(list(numbers))
for i in range(1,90,5):
  print(i)
