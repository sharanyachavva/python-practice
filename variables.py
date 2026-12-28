import sys
name="sharanya"
age=22
cgpa=7.89
result=True
colors=["blue", "pink" , "yellow"]
marks=(90,80,70)
set={1,2,3}
dict={name:"sony",age:27}
print(sys.getsizeof(name))
print(sys.getsizeof(age))
print(sys.getsizeof(cgpa))
print(sys.getsizeof(result))
print(sys.getsizeof(colors))
print(sys.getsizeof(marks))
print(sys.getsizeof(set))
print(sys.getsizeof(dict))



a=int(input("enter a number"))
b=0
for i in range(1,3):
  b=b+a
print(b)     