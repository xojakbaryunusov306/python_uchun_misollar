guruh1=set()
guruh2=set()
n=int(input("1-guruh talabalari soni: "))
for i in range(n):
    ism=input("Ism kiriting: ")
    guruh1.add(ism)
m=int(input("2-guruh talabalari soni: "))
for i in range(m):
    ism=input("Ism kiriting: ")
    guruh2.add(ism)
print("Ikkala guruhda ham o'qiydiganlar:",guruh1 & guruh2)
print("Faqat birinchi guruhdagilar:",guruh1-guruh2)
print("Jami noyob talabalar soni:",len(guruh1 | guruh2))