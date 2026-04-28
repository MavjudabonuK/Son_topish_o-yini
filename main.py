# 1-bosqich: Kompyuter son o'ylaydi
import random

def son_top(x=10):
    tasodifiy_son = random.randint(1, x)
    print(f"Men 1 dan {x} gacha son o'yladim. Topa olasanmi?")
    taxminlar = 0

    while True:
        taxminlar += 1
        taxmin = int(input(">>>"))

        if taxmin < tasodifiy_son:
            print("Xato. Men o'ylagan son bundan kattaroq. Yana harakat qiling:")
        elif taxmin > tasodifiy_son:
            print("Xato. Men o'ylagan son bundan kichikroq. Yana urinib ko'ring:")
        else:
            print(f"TABRIKLAYMIZ! {taxminlar} ta taxmin bilan topdingiz.")
            break
            
    return taxminlar


son_top(10)