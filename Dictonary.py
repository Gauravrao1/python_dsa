dict_name ={
        "Roll 61":"Ayush",
        'Roll 75':"Utkarsh",
        'Roll 92':"Vanshika",
        "Roll 94":"Ikbal"
}
print (dict_name['Roll 61'])
result ={}
def fib(n):
        if n in result:
             return result[n]
        if n==0:
                return 0
        elif n==1:
                return 1
        else:
              result[n]=(fib(n-1)+fib(n-2))
        return result[n]
for i in range(10):
        print(fib(i),end=",")