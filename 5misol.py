son=int(input("Son kiriting:"))
tub=True
if son<=1:
    tub=False
else:
    for i in range(2,son):
        if son%i==0:
            tub=False
            break
if tub==True:
    print("Tub son")
else:
    print("Tub son emas")
