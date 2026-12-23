Feature: Order Transaction
  Tests related to order transaction

  Scenario Outline: Verify orders created through API successfully and then deleted
    Given place the item order with <username> and <password>
    And the user is on landing page
    When I login to portal with <username> and <password>
    And navigate to orders page
    Then all created orders should be verified successfully
    And orders are deleted successfully
    Examples:
      | username                      | password             |
      | rohan.singh@example.com       | Rohan.singh123       |
      | aditya.kulkarni@example.com   | Aditya.kulkarni123   |
      | tushar.nair@example.com       | Tushar.nair123       |
      | noah.jackson@example.com      | Noah.jackson123      |
      | abhishek.pillai@example.com   | Abhishek.pillai123   |


  Scenario Outline: Verify created order details match API response
    Given place the item order with <username> and <password>
    And the user is on landing page
    When I login to portal with <username> and <password>
    And navigate to orders page
    Then order id should match API response
    And product details should match API response
    Examples:
      | username                          | password                   |
      | nikhil.chatterjee@example.com     | Nikhil.chatterjee123       |


#  Scenario Outline: Verify multiple orders can be created and validated
#    Given place multiple item orders with <username> and <password>
#    When user navigates to orders page
#    Then all orders should be displayed successfully
#    Examples:
#      | username                     | password             |
#      | tushar.nair@example.com      | Tushar.nair123       |