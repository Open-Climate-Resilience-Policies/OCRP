Feature: Use the policy library with a keyboard
  In order to read policies without a mouse
  As a keyboard user
  I want focus to stay in a useful place when the page changes

  Scenario: BDD-005 keyboard focus moves to the new policies after changing page
    Given the policy site is available
    When the visitor moves through every page of the policy library with the keyboard
    Then focus moves to the first policy on each new page
    And focus is not lost when the next-page control is hidden on the last page

  Scenario: BDD-006 Escape closes the Policy Assistant and its hint
    Given the visitor has opened the Policy Assistant with the keyboard
    When the visitor presses Escape
    Then the Policy Assistant closes
    And its hint closes
    And focus returns to the Policy Assistant button
