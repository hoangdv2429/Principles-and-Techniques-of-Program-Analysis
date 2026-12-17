Feature: Discount policy at the threshold
  Scenario Outline: Boundary and ordinary values
    Given a subtotal of <subtotal>
    Then the total should be <total>

    Examples:
      | subtotal | total |
      | 99       | 99    |
      | 100      | 90    |
      | 120      | 110   |
