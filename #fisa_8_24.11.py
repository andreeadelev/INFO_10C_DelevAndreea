#fisa_8_24.11.2026

print("pr1")
titlu = input("Introduceți titlul cărții: ")
autor = input("Introduceți numele autorului: ")
print(f"Carte: {titlu}")
print(f"Autor: {autor}")

print("pr2")
t = float(input("Introduceți temperatura reală (în grade Celsius): "))
u = int(input("Introduceți umiditatea (în procente, între 0 și 100): "))
print(f"Temperatura: {t:.1f} C; umiditate: {u}%")

print("pr3")
z = int(input("Introduceți ziua (1-31): "))
l = int(input("Introduceți luna (1-12): "))
a = int(input("Introduceți anul (1-9999): "))
print(f"Data: {z:02d}.{l:02d}.{a:04d}")

print("pr4")
g = int(input("Introduceți numărul de gazde (≥ 0): "))
o = int(input("Introduceți numărul de oaspeți (≥ 0): "))
print("Gazde", g, sep=': ', end=' | ')
print("Oaspeți", o, sep=': ')

print("pr5")
m = float(input("Introduceți lungimea în metri (≥ 0): "))
cm = m * 100
print(f"Lungime: {cm:.1f} cm")
# Corectare: Se folosește f-string pentru a afișa rezultatul cu o zecimală.

print("pr6")
e = float(input("Introduceți suma în EUR (≥ 0): "))
c = float(input("Introduceți cursul în MDL pentru 1 EUR (> 0): "))
MDL = e * c
print(f"EUR: {e:.2f}")
print(f"MDL: {MDL:.2f}")

print("pr7")
nume = input("Introduceți numele produsului (max 12 caractere): ")
pretul = float(input("Introduceți pretul produsului ( 0 ≤ p ≤ 9999.99)"))
print(f"Produs: {nume:<12} | Pret: {pretul:>8.2f} MDL")

print("pr8")
v = float(input("Introduceți volumul real (≥ 0): "))
c = float(input("Introduceți capacitatea reală (> 0): "))
r = v / c
print(f"Umplere: {r:.1%}")
