#fibonnaci
#fib(n)={
       # 0,n=0
     #   1,n=1

#fib(n-1)+fib(n-2),otherwise}
def fibbonacci(a):
        if a ==0:
                return 0
        elif a==1:
                return 1
        else:
                return(fibbonacci(a-1)+fibbonacci(a-2))

for i in range(10):     
  print(fibbonacci(i),end=" ")

#memoization 
#is the procees where we store our program in a function and when we need we can call it and use in other class
