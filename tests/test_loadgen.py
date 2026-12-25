import random

import pytest
from loadgen import add_noise, target_rate


def test_day_starts_at_average_traffic():
    assert target_rate(0) == pytest.approx(20)


def test_traffic_peaks_a_quarter_into_the_day():
    assert target_rate(900) == pytest.approx(35)


def test_same_seed_gives_same_noise():
    first = add_noise(30, random.Random(7))
    second = add_noise(30, random.Random(7))
    assert first == second
