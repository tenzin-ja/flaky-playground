"""Stable tests: these should always pass."""

import os  # unused on purpose, so the lint job fails

import pytest

from cart import Cart


def test_add_item():
    cart = Cart()
    cart.add("booster", 499)
    assert cart.items["booster"] == (499, 1)


def test_add_same_item_twice_increases_quantity():
    cart = Cart()
    cart.add("booster", 499)
    cart.add("booster", 499, quantity=2)
    assert cart.items["booster"] == (499, 3)


def test_remove_item():
    cart = Cart()
    cart.add("sleeve", 199)
    cart.remove("sleeve")
    assert cart.items == {}


def test_total_with_discount():
    cart = Cart()
    cart.add("binder", 2000)
    assert cart.total_cents(discount_percent=10) == 1800


@pytest.mark.parametrize("price,qty", [(-1, 1), (100, 0)])
def test_rejects_invalid_input(price, qty):
    with pytest.raises(ValueError):
        Cart().add("bad", price, qty)
