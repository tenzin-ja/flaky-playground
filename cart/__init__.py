"""A tiny shopping-cart module. It's just something for the tests to exercise."""


class Cart:
    def __init__(self) -> None:
        self.items: dict[str, tuple[int, int]] = {}  # name -> (unit_price_cents, quantity)

    def add(self, name: str, unit_price_cents: int, quantity: int = 1) -> None:
        if unit_price_cents < 0 or quantity <= 0:
            raise ValueError("price must be >= 0 and quantity > 0")
        price, qty = self.items.get(name, (unit_price_cents, 0))
        self.items[name] = (price, qty + quantity)

    def remove(self, name: str) -> None:
        self.items.pop(name, None)

    def total_cents(self, discount_percent: int = 0) -> int:
        subtotal = sum(price * qty for price, qty in self.items.values())
        return subtotal * (100 - discount_percent) // 100
