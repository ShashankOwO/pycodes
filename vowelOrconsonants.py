arr=['a','d','a','e','i','o','u']

vowels = [v for v in arr if v in 'aeiou']

consonants = [c for c in arr if c not  in 'aeiou']

print(f"Vowels:{vowels}")
print(f"Consonants:{consonants}")


