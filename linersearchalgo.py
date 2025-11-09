list1 =[23,76,12,0,56,34,-1,1000]
num = -1
def algo (list1,num):
        for i in list1:
             if i == num:
                 return True                #complexity -o(n)
           
        return False
print(algo(list1,num))