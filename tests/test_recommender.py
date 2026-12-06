from app.config import Settings
from app.data import PRODUCTS
from app.recommender import age_group_of, recommend
from app.schemas import Pet


def make_pet(species="dog", age_years=0.5):
    return Pet(id=1, name="Rex", species=species, age_years=age_years, weight_kg=6.2)

def test_age_groups():
    assert age_group_of(0.5) == "young"
    assert age_group_of(1) == "adult"
    assert age_group_of(7.9) == "adult"
    assert age_group_of(8) == "senior"

def test_only_same_species():
    items = recommend(make_pet(species="cat", age_years=3), PRODUCTS, k=20)
    assert items
    assert all(item.product.species == "cat" for item in items)

def test_other_age_groups_are_excluded():
    items = recommend(make_pet(age_years=0.5), PRODUCTS, k=20)
    groups = {item.product.age_group for item in items}
    assert groups == {"young","all"}

def test_sorted_by_score():
    items = recommend(make_pet(), PRODUCTS, k=20)
    scores = [item.score for item in items]
    assert scores == sorted(scores, reverse=True)

def test_bonus_changes_the_winner():
    small = recommend(make_pet(), PRODUCTS, k=1, age_match_bonus=50)
    big = recommend(make_pet(), PRODUCTS, k=1, age_match_bonus=200)
    assert small[0].product.id == 4 # to'p: 520 ball
    assert big[0].product.id == 1 # ozuqa: 340 + 200 = 540 ball

def test_settings_read_environment(monkeypatch):
    monkeypatch.setenv("MOMIQ_AGE_MATCH_BONUS","200")
    assert Settings(_env_file=None).age_match_bonus == 200