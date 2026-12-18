ed = {
    1: "бир",
    2: "эки",
    3: "үч",
    4: "төрт",
    5: "беш",
    6: "алты",
    7: "жети",
    8: "сегиз",
    9: "тогуз"
}

des = {
    1: "он",
    2: "жыйырма",
    3: "отуз",
    4: "кырк",
    5: "элүү",
    6: "алтымыш",
    7: "жетимиш",
    8: "сексен",
    9: "токсон"
}


def privet():
    print("Саламатсыздарбы! Бул долбоор кыргыз тилиндеги сандарды жакшыраак түшүнүүгө жардам берет.")
    print("Здравствуйте! Этот проект поможет разобраться с числами на кыргызском языке.")
    print("------------------------------------------------------------")


def vvod_chisla():
    s = input("Сан жазыңыз (введите целое число): ")
    return int(s)


def edinicy(n):
    if n in ed:
        return ed[n]
    return ""


def desyatki(n):
    if n == 0:
        return ""
    d = n // 10
    o = n % 10
    slova = []
    if d > 0:
        slova.append(des[d])
    if o > 0:
        slova.append(edinicy(o))
    return " ".join(slova)


def sotni(n):
    if n == 0:
        return ""
    s = n // 100
    ost = n % 100
    slova = []
    if s == 1:
        slova.append("жүз")
    elif s > 1:
        slova.append(edinicy(s) + " жүз")
    hvost = desyatki(ost)
    if hvost != "":
        slova.append(hvost)
    return " ".join(slova)


def tysyachi(n):
    if n == 0:
        return ""
    if n == 1:
        return "миң"
    return sotni(n) + " миң"


def milliony(n):
    if n == 0:
        return ""
    return sotni(n) + " миллион"


def skleit(spisok):
    res = []
    for x in spisok:
        if x != "":
            res.append(x)
    return " ".join(res)


def perevod(n):
    if n == 0:
        return "нөл"
    if n < 0:
        return "минус " + perevod(-n)

    m = n // 1000000
    ost = n % 1000000
    t = ost // 1000
    s = ost % 1000

    kuski = [milliony(m), tysyachi(t), sotni(s)]
    return skleit(kuski)


def main():
    privet()
    try:
        num = vvod_chisla()
        otvet = perevod(num)
        print("Натыйжа / Результат:", otvet)
    except ValueError:
        print("Ката! Сураныч, бүтүн сан жазыңыз.")


main()