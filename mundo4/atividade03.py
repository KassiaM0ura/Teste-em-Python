import random

tupla=[]

for num in range(5):
  tupla.append(random.randint(1,6))

print(tupla)

menor=min(tupla)
maior=max(tupla)

print(f"O menor numero é {menor}")
print(f"O maior numeor é {maior}")