from modules.recipe_engine import generate_recipe

def test_klepon():
    r=generate_recipe('Klepon',4)
    assert r['name']=='Klepon'
    assert len(r['ingredients']) > 0
