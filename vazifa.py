#1 misol
n=int(input("Nechta son kiritasiz: "))
s=[]
for i in range(n):
    son=int(input("Son kiriting: "))
    s.append(son)
if len(s)!=len(set(s)):
    print("Takrorlanuvchi son bor")
    for son in s:
        if s.count(son)>1:
            if s.index(son)==s.index(son):
                print(son)
else:
    print("Takrorlanuvchi son yo'q")