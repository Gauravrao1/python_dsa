#benchmarking technique
import time
list1 =[1,23,345,4567,78965]
start_time = time.time()
sum = 0
for i in list1:
        sum =sum+i
end_time =time.time()
time_taken =end_time-start_time
print(time_taken)
#big-0 notaion

