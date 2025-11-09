class Expo:
        def __init__(self,m,n):
                self.base = m
                self.power = n
        def result(self):
                print("m raised to n = ",  self.base**self.power)
        
        
obj1 =Expo(2,3)
obj1.result()
obj1 =Expo(4,5)
obj1.result()
class div:
        def __init__(self,a,b):
                self.base = a
                self.power = b
        def result(self):
                print("a divded by  b = ",  self.base,"/",self.power ,'=', self.base / self.power)
        
        
obj1 =div(20,2)
obj1.result()

                
                
