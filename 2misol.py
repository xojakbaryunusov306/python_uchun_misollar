yil=int(input("Yil kiriting: "))
if yil%400==0:
    print("Ha kabisa yili")
elif yil%100==0 and yil%4==0:
    print("Ha kabisa yili")
else:
    print("Yoq kabisa yili emas")