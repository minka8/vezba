from prosek import prosek

def test_obican_prosek():
    assert prosek([8, 9, 10]) == 9

def test_prazna_lista():
    assert prosek([]) is None