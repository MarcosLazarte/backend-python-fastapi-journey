from src.exercises.y2026_02.python_basics.ex03_filter_even_numbers import buscar_pares

def test_empty_list_returns_empty():
    assert buscar_pares([]) == []

def test_mixed_numbers_retuns_only_even():
    assert buscar_pares([1,2,3,4,5,6]) == [2,4,6]

def test_odd_numbers_retunrs_empty():
    assert buscar_pares([1,3,5,7,9,11]) == []