arr = ['banana', 'apple', 'orange', 'kiwi', 'banana', 'apple', 'banana']
freq={}

for fruit in arr:
    if fruit in freq:
        freq[fruit] = freq[fruit] + 1
    else:
        freq[fruit] = 1

print(freq)







#for k,v in freq.items():
#   print(f"{k}:{v}")










































#freq[fruit]=freq.get(fruit,0)+1