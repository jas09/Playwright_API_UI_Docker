Feature: Order Management
  Tests related to managing orders
  Background:
    Given the user is on landing page

  Scenario Outline: Verify user can search order by order id
    When I login to portal with <username> and <password>
    And navigate to orders page
    And search order using order id
    Then matching order should be displayed
    Examples:
      | username                  | password           |
      | rohan.singh@example.com   | Rohan.singh123     |


  Scenario Outline: Verify deleted order is not displayed
    Given place the item order with <username> and <password>
    When I login to portal with <username> and <password>
    And navigate to orders page
    And delete the created order
    Then deleted order should not be visible

    Examples:
      | username                  | password           |
      | rohan.singh@example.com   | Rohan.singh123     |


  Scenario Outline: Verify orders page loads correctly
    When I login to portal with <username> and <password>
    And navigate to orders page
    Then orders table should be displayed
    And order headers should be displayed
    And pagination should be displayed

    Examples:
      | username                  | password           |
      | rohan.singh@example.com   | Rohan.singh123     |