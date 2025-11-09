x=56
y =44
z =x -y
print(z)
#dyana,mic langauge
#operator
#Arithmatic:+ - */, %,//(integer which remains)
print(x/y)
print(x%y)
print(x//y)
# Assigment operator:=,+=,-=,*=
x=5 
y=10
x+=y
print(x)
#comporsion result true ir false
#>,<,==,<=,>=
print(x==y)
#logical operator
print((x==y) or (x>y))


#datatype

'''1.int
2.string
3.Boolean
and many more'''

name="samarth"
print(name)
print("my name is : ",name)


#loops

'''1. for loop
2. while loop'''

#conditional statement

'''1.if
2.elif
3.else'''

x=5
y=10

if((x*2)==y):
        print(y,"is double of",x)
else:
        print("Good joke")
        
a =15
if(a%7==0):
        print(a,"is diviisble by 7")
else:
        print(a,"is not divisible by 7")
num = 77
rem = num%7
if (rem == 0):
        print(num,"is divisble by 7")
else:
        print(num,"is divisble by 7")

#list

list=[10,20,30,"samarth",23.45,False]
print(list)
list.append(4)     #used to add element at last
list.insert(2,"gaurav")       #used to add element at any position
print(list)
list.pop(3)              #to delete any element from list

print(list.index("samarth"))    #to get index number of any element


#for loop and while 
list=[10,20,30,40,50,60]
l=[]
for i in list:
        print(i)
        l.append(i*2)
print(l)


#practice code
list=[10,20,30,40,50,60]
a=1
for i in list:
        a *=i
print(a)
a=[]
for i in range(10,50,4):
        a.append(i)
print(a)
#function
def fn_name(x,y):
        z= x+y
        return z
result = fn_name(100,200)
print(result)
list1=[10,20,30,40,50,60]
def mult(list1):
    result = 1
    for i in list1:
      result =result*i 
    
    return result
print(mult(list1))
