#call itself
#basse condition
#reacale toward base conditon
#fact(n)={1,if n=0  # n*fact(n-1,otherwise)}
def factorial(n):
        if n==0:
                return 1
        else:
                return (n*factorial(n-1))
       
print(factorial(5))

                