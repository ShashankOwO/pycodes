a = [5,10,15,20,25]

odd=[val for val in a if val%2!=0]

even=[val for val in a if val%2==0]

print(f"Odd {odd}")
print(f"Even {even}")