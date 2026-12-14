import pytest

from ghlab import activation_price, position_size, trailing_stop


def test_position_size_long_and_short():
    assert position_size(10_000, 0.01, 3_000, 2_940) == pytest.approx(1.6666667, rel=1e-6)
    assert position_size(10_000, 0.01, 3_000, 3_060) == pytest.approx(1.6666667, rel=1e-6)


def test_position_size_validation():
    with pytest.raises(ValueError):
        position_size(0, 0.01, 100, 99)
    with pytest.raises(ValueError):
        position_size(1_000, 1.5, 100, 99)
    with pytest.raises(ValueError):
        position_size(1_000, 0.01, 100, 100)


def test_activation_price_long_includes_fees_and_target():
    price = activation_price(3_000, "long", fee_rate=0.0005, target_margin_return=0.15, leverage=3)
    assert price == pytest.approx(3_000 * 1.051)


def test_activation_price_short_symmetric():
    price = activation_price(3_000, "short", fee_rate=0.0005, target_margin_return=0.15, leverage=3)
    assert price == pytest.approx(3_000 * 0.949)


def test_activation_price_rejects_unknown_side():
    with pytest.raises(ValueError):
        activation_price(3_000, "up", 0.0005, 0.1)


def test_trailing_stop_long_and_short():
    assert trailing_stop(3_153, "long", 0.02) == pytest.approx(3_153 * 0.98)
    assert trailing_stop(2_847, "short", 0.02) == pytest.approx(2_847 * 1.02)


def test_trailing_stop_validation():
    with pytest.raises(ValueError):
        trailing_stop(100, "long", 0)
    with pytest.raises(ValueError):
        trailing_stop(-1, "long", 0.02)


def test_position_size_rejects_non_positive_prices():
    with pytest.raises(ValueError):
        position_size(1_000, 0.01, -100, 99)


def test_activation_price_rejects_negative_inputs_and_impossible_move():
    with pytest.raises(ValueError):
        activation_price(100, "long", -0.01, 0.1)
    with pytest.raises(ValueError):
        activation_price(100, "long", 0.0, 0.1, leverage=0)
    with pytest.raises(ValueError):
        activation_price(100, "long", 0.3, 0.5, leverage=1.0)


def test_trailing_stop_rejects_callback_above_one():
    with pytest.raises(ValueError):
        trailing_stop(100, "short", 1.5)
