# 8
soat = int(input("Soatni kiriting : "))

if 6 <= soat < 12:
    print("Ertalab kofe iching")
elif 12 <= soat < 18:
    print("Tushlik vaqti")
else:
    print("Bu vaqt uchun maxsus xabar yoq")

# 9
foiz = int(input("Telefon batareyasi foizini kiriting: "))

if foiz > 80:
    print("Batareya yaxshi holatda")
elif 50 < foiz <= 80:
    print("Batareya ortacha ehtiyot boling")
elif 20 < foiz <= 50:
    print("Batareya kam zaryad qiling")
else:
    print("Batareya juda kam darhol zaryad qiling")

# 10
masofa = float(input("Masofani kilometrda kiriting: "))

if masofa < 2:
    print("Piyoda yurin")
elif 2 <= masofa < 10:
    print("Velosipedda boring")
elif 10 <= masofa < 50:
    print("Avtobusda boring")
else:
    print("Poyezd yoki mashina tanlang")
