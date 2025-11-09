# only on sorted data 
list1 = [2,5,6,8,9,15,20]
item = 15
def binary_search(list1,item):
       
        first =0
        last =len(list1)-1
        found = False
        
        while(first <= last ) and (found == False): #Binary Search Sorted data o(log n)
                middle =(first+last )//2
                if list1[middle]== item:
                        return True
                else:
                   if list1[middle]>item:
                           last =middle-1
                   if list1[middle]< item:
                           first =middle+1
                           
        return found
