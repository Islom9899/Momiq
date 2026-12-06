"""Tavsiyachi v0: ML yo'q, faqat oddiy qoidalar.

Muhimi- funksiyaning "shartnomasi": hayvon va mahsulotlar kiradi,
tavsiyalar ro'yxati chiqadi. 3-jildda ichidagi qoidalarni ML model bilan
ML model bilan almashtiramiz, lekin shartnoma o'zgarmaydi.
"""

from app.schemas import AgeGroup,Pet,Product, Recomendation

def age_group_of(age_years: float) ->AgeGroup:
    """Yoshnni guruhga aylantiradi.Soddalashtirilgan: it va mushuk uchun bir xil."""
    if age_years<1:
        return "young"
    if age_years<8:
        return "adult"
    return"senior"

def recommend(
        pet:Pet,
        products:list[Product],
        k:int=5,
        age_match_bonus: int=50,
)->list[Recomendation]:
    """Hayvonga mos eng yaxshi k ta mahsulotni qaytaradi."""
    pet_group = age_group_of(pet.age_years)
    scored: list[Recomendation] = []

    for product in products:
        #1-qoida boshqa turdagi mahsulot kerak emas
        if product.species!=pet.species:
            continue
        #2-qoida: boshqa yosh guruhi uchun mahsulot kerak emas.
        if product.age_group not in ("all", pet_group):
            continue

        # 3-qoida: ball = ommaboplik (+ yoshga aniq mos bo'lsa bonus).
        score = float(product.popularity)
        reason = "Ommabop mahsulot"
        if product.age_group == pet_group:
            score+= age_match_bonus
            reason = f"{pet.name}ning yoshiga mos"

        scored.append(Recomendation(product=product, score=score,reason=reason))

    # Balli yuqorisi oldinda: ball teng bo'lsa id'si kichigi oldinda.
    scored.sort(key=lambda r: (-r.score, r.product.id))
    return scored[:k]
