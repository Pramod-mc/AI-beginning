

def hello(name , age=22):
  print("hello every one")
  print(f"name: {name} age: {age}")
hello("pramod", 21);
hello("pram")
hello(age=22,name="monu")

def sum(*x):
  print(x)

sum(1,2,3)