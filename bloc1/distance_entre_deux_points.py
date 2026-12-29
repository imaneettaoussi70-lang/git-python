#Le programme demande : x1, y1, x2, y2, dans cet ordre. Il affiche : la distance, avec deux chiffres après la virgule.
import math
x1=float(input("x1 :"))
y1=float(input("y2 :"))
x2=float(input("x2 :"))
y2=float(input("y2 :"))
distance = math.sqrt((x2 - x1)**2 + (y2 - y1)**2)
print(f"distance: {distance:.2f}")
