Feature: Outline truoc
  Scenario Outline: Bang gia
    Given a subtotal of <subtotal>
    Then the total should be <total>

    Examples:
      | subtotal | total |
      | 99       | 99    |
      | 100      | 90    |

  Scenario: Ca thuong
    Given a subtotal of 120
    Then the total should be 110
