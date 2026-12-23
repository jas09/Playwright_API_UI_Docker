Feature: Login Functionality

  Tests related to user authentication

  Scenario Outline: Verify user login successfully

    Given the user is on landing page
    When I login to portal with <username> and <password>
    Then user should be navigated to dashboard page

    Examples:
      | username                    | password             |
      | rohan.singh@example.com     | Rohan.singh123       |
      | aditya.kulkarni@example.com | Aditya.kulkarni123   |


  Scenario Outline: Verify login fails for invalid credentials

    Given the user is on landing page
    When I login to portal with <username> and <password>
    Then login error message should be displayed

    Examples:
      | username                | password      |
      | rohan.singh@example.com | Invalid123    |
      | invalid@test.com        | Test123       |

  Scenario: Verify login with blank username

  Given the user is on landing page
  When I login with blank username and valid password
  Then validation message should be displayed for username


  Scenario: Verify login with blank username

  Given the user is on landing page
  When I login with blank username and valid password
  Then validation message should be displayed for username


  Scenario: Verify login with blank password

  Given the user is on landing page
  When I login with valid username and blank password
  Then validation message should be displayed for password


  Scenario: Verify login fails when username case is changed

  Given the user is on landing page
  When I login to portal with ROHAN.SINGH@EXAMPLE.COM and Rohan.singh123
  Then login error message should be displayed

  Scenario: Verify login fails when password case is changed

  Given the user is on landing page
  When I login to portal with rohan.singh@example.com and ROHAN.SINGH123
  Then login error message should be displayed

  Scenario Outline: Verify user logout successfully

  Given the user is on landing page
  When I login to portal with <username> and <password>
  And user clicks on sign out
  Then user should be navigated to login page

  Examples:
    | username                | password           |
    | rohan.singh@example.com | Rohan.singh123     |