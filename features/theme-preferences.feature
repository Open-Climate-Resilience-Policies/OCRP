Feature: Theme and motion preferences
  In order to read the site comfortably in my environment
  As a visitor
  I want the site to respect System, Light, Dark, high-contrast, and reduced-motion settings

  Scenario: BDD-009 visitor can choose System, Light, or Dark theme
    Given the policy site is available
    When the visitor chooses System
    Then the site follows the operating system colour scheme
    When the visitor chooses Dark
    Then dark mode is applied even when the operating system is light
    And the choice persists after a reload
    When the visitor chooses Light
    Then light mode is applied even when the operating system is dark
    And the choice persists after a reload
    When the visitor returns to System
    Then the site follows the operating system again

  Scenario: BDD-010 the site respects reduced-motion and forced-colour preferences
    Given the policy site is available
    When the visitor has reduced motion enabled
    Then transitions and smooth scrolling are effectively disabled
    When the visitor has forced colours enabled
    Then controls retain visible borders and focus indicators
