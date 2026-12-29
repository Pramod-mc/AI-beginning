

def hello(name:str , age=22):
  print(f"name: {name} age: {age}")
hello("pramod", 21);
hello("pram")
hello(age=22,name="monu")

def sum(*x):
  print(x)

sum(1,2,3)

def total(**value):
  temp=0
  for k,v in value.items():
    temp+=v
    print(f"key:{k} value:{v}")
  return temp

print(total(a=10,b=20,c=30))