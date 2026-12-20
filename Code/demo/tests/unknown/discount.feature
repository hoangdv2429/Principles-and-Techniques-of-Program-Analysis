Feature: Discount policy
  Scenario: Ordinary discounted purchase
    Given a subtotal of 120
    Then the total should be 110
