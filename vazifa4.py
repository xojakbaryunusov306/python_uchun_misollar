gap=input("Gap kiriting: ").lower()
unli={'a','e','i','o','u'}
bor=set()
for harf in gap:
    if harf in unli:
        bor.add(harf)
print("Har xil unli harflar soni:",len(bor))
print("Ishlatilgan unlilar:",sorted(bor))
print("Ishlatilmagan unlilar:",sorted(unli-bor))