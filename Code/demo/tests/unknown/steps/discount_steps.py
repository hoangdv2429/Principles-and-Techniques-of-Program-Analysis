from behave import given, then
from discount import total_after_discount

@given("a subtotal of {value:d}")
def subtotal(context, value):
    context.subtotal = value

@then("the total should be {expected:d}")
def total(context, expected):
    assert total_after_discount(context.subtotal) == expected
