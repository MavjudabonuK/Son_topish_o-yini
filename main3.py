import random

# 1. Siz topadigan qism
def son_top(x=10):
    tasodifiy_son = random.randint(1, x)
    print(f"Men 1 dan {x} gacha son o'yladim. Topa olasizmi?")
    taxminlar = 0
    while True:
        taxminlar += 1
        taxmin = int(input(">>>"))
        if taxmin < tasodifiy_son:
            print("Kattaroq son ayting:")
        elif taxmin > tasodifiy_son:
            print("Kichikroq son ayting:")
        else:
            print(f"Topdingiz! {taxminlar} ta urinish.")
            break
    return taxminlar

# 2. Kompyuter topadigan qism
def son_top_pc(x=10):
    input(f"1 dan {x} gacha son o'ylang va istalgan tugmani bosing.")
    quyi, yuqori = 1, x
    taxminlar = 0
    while True:
        taxminlar += 1
        if quyi != yuqori:
            taxmin = random.randint(quyi, yuqori)
        else:
            taxmin = quyi
        javob = input(f"Siz {taxmin} sonini o'yladingiz: to'g'ri (t), "
                      f"kattaroq (+), yoki kichikroq (-): ").lower()
        if javob == "-":
            yuqori = taxmin - 1
        elif javob == "+":
            quyi = taxmin + 1
        else:
            break
    return taxminlar

# 3. O'yinni boshqarish
def play(x=10):
    yana = True
    while yana:
        t_user = son_top(x)
        t_pc = son_top_pc(x)
        
        if t_user < t_pc:
            print(f"Siz {t_user}-{t_pc} hisobida yutdingiz!")
        elif t_user > t_pc:
            print(f"Men {t_pc}-{t_user} hisobida yutdim!")
        else:
            print(f"Durrang! Ikkalamiz ham {t_user} ta urinishda topdik.")
        
        # Xatolikka chidamli qism:
        yana_javob = input("Yana o'ynaymizmi? Ha(1)/Yo'q(istalgan tugma): ")
        yana = True if yana_javob == '1' else False

play()