import math

def calcular_bhaskara(A=0, B=0, C=0):
  if A == 0:
    return "não e uma equação do 2⁰ grau"
  delta = B**2 - 4*A*C
  if delta < 0:
    return "raiz não exata"
  x1 = (-B - math.sqrt(delta)) / (2*A)
  x2= (-B + math.sqrt(delta)) / (2*A)
  print(f"x1 = {x1}")
  print(f"x2 = {x2}")

print(calcular_bhaskara(10, 200, 12))



