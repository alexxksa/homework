from utils import calculate_discount, is_even, get_full_name


def test_discount_20():
    assert calculate_discount(100, 20) == 80


def test_discount_50():
    assert calculate_discount(200, 50) == 100


def test_discount_0():
    assert calculate_discount(100, 0) == 100


def test_discount_zero_price():
    assert calculate_discount(0, 20) == 0


def test_discount_other():
    assert calculate_discount(80, 25) == 60


def test_even_positive():
    assert is_even(4) is True


def test_odd_positive():
    assert is_even(5) is False


def test_even_negative():
    assert is_even(-4) is True


def test_odd_negative():
    assert is_even(-5) is False


def test_even_zero():
    assert is_even(0) is True


def test_full_name():
    assert get_full_name("John", "Smith") == "John Smith"


def test_short_name():
    assert get_full_name("Li", "Wang") == "Li Wang"


def test_long_name():
    assert get_full_name("Alexandra", "Myroshnychenko") == "Alexandra Myroshnychenko"


def test_one_letter_names():
    assert get_full_name("A", "B") == "A B"


def test_another_name():
    assert get_full_name("Mary Jane", "Watson") == "Mary Jane Watson"