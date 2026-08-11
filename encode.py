import sys
import random
name = sys.argv[1]

s = ""

def tobase(val: int, base: int) -> str:
    result: str = ""
    
    a, b = val, 0
    while a:
        a, b = divmod(a, base)
        result = str(b) + result
    
    return result

choice: int = random.randint(0, 3)
for char in name:
    asc = ord(char)
    
    choice += random.randint(1, 3)
    choice %= 4
    if choice == 0:
        s += tobase(asc, 9) + "+"
    elif choice == 1:
        s += tobase(asc, 7)[::-1] + "-"
    elif choice == 2:
        s += str(int(tobase(asc, 8)) * 2) + "*"
    elif choice == 3:
        r = random.randint(0, 9)
        s += f"{asc^r}{r}/"

print(s)