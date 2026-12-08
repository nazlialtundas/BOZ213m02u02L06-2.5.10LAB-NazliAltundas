#m02u02l06
# Bir Sözcük Bul

word = input("Bulmak istediğiniz sözcüğü girin: ")
strn = input("Aramak istediğiniz stringi girin: ")

bulundu = True
start = 0

for char in word:
    pos = strn.lower().find(char.lower(), start)

    if pos == -1:
        bulundu = False
        break

    start = pos + 1

if bulundu:
    print("Evet")
else:
    print("Hayır")
