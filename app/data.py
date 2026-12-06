"""Vaqtinchalik "baza": ma'lumot xotirada turadi va server o'chsa yo'qoladi.
2-jildda buni PostgerSQL bilan almashtiramiz."""

from app.schemas import Pet,Product

PRODUCTS: list[Product] = [
Product(id=1, name="Kuchukcha uchun quruq ozuqa", species="dog"
,
category="food", age_group="young", price=120000, popularity=340),
Product(id=2, name="Katta itlar uchun quruq ozuqa", species="dog"
,
category="food", age_group="adult", price=150000, popularity=410),
Product(id=3, name="Keksa itlar uchun yumshoq ozuqa", species="dog"
,
category="food", age_group="senior", price=165000, popularity=120),
Product(id=4, name="Chiyillaydigan to'p", species="dog"
,
category="toy", age_group="all", price=25000, popularity=520),
Product(id=5, name="Kuchukchalar uchun g'ajigich", species="dog"
,
category="toy", age_group="young", price=32000, popularity=210),
Product(id=6, name="Itlar uchun shampun", species="dog"
,
category="care", age_group="all", price=48000, popularity=180),
Product(id=7, name="Sayr uchun bo'yinbog' va tasma", species="dog"
,
category="accessory", age_group="all", price=76000, popularity=260),
Product(id=8, name="Mushukcha uchun sutli ozuqa", species="cat"
,
category="food", age_group="young", price=98000, popularity=300),
Product(id=9, name="Mushuk uchun tovuqli konserva", species="cat"
,
category="food", age_group="adult", price=18000, popularity=610),
Product(id=10, name="Keksa mushuklar uchun parhez ozuqa", species="cat"
,
category="food", age_group="senior", price=140000, popularity=90),
Product(id=11, name="Patli o'yinchoq tayoqcha", species="cat"
,
category="toy", age_group="all", price=22000, popularity=450),
Product(id=12, name="Tirnoq charxlagich", species="cat"
,
category="accessory", age_group="all", price=95000, popularity=230),
]

# kalit - hayvon id'si, qiymat - Pet obyekti.
PETS: dict[int, Pet] = {}

def next_pet_id() -> int:
    """Yangi hayvon uchun bo'sh id qaytardi: 1,2,3,..."""
    return max(PETS, default=0) + 1