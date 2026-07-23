arr=[1,2,3,4,5]

square=[x**2 for x in arr]

print(f"squared_numbers:{square}")


temp=[]
for x in arr:
   temp.append(x**2)
