"""Tiny integer-based discount policy used only for a demonstration."""


def total_after_discount(subtotal: int) -> int:
    if subtotal < 0:
        raise ValueError("subtotal must be nonnegative")
    if subtotal >= 100:
        return subtotal - 10
    return subtotal
