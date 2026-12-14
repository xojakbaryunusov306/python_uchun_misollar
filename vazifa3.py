gap1=input("Birinchi gapni kiriting: ").lower().split()
gap2=input("Ikkinchi gapni kiriting: ").lower().split()
s1=set(gap1)
s2=set(gap2)
natija=s1 ^ s2
print("Faqat bitta gapda uchraydigan so'zlar:")
print(sorted(natija))