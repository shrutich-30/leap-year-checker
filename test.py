from leapyear import is_leap_year


def test_2000():
    assert is_leap_year(2000)


def test_1900():
    assert not is_leap_year(1900)


def test_2024():
    assert is_leap_year(2024)


def test_2023():
    assert not is_leap_year(2023)


def test_2400():
    assert is_leap_year(2400)
