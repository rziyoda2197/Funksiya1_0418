#1
def musbat_sonlar(royxat):
    return [x for x in royxat if x > 0]

#2
def ikkinchi_katta(royxat):
    uniq = list(set(royxat))
    uniq.sort()
    return uniq[-2]

#3
def harf_soni(matn, harf):
    return matn.count(harf)

#4
def ildiz(son):
    return son ** 0.5

#5
def tekshir(matn1, matn2):
    return matn1 == matn2
