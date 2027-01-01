Feature: View policy details
  In order to evaluate policy requirements and evidence
  As a site visitor
  I want to open a policy from the policy library and read its detail page

  Scenario: BDD-002 visitor can open a policy detail page from the policy library
    Given the policy site is available
    When the visitor opens the policy library
    And the visitor selects a listed policy
    Then the policy detail page is displayed
    And the page includes the policy title
    And the page provides a way back to the policy library

  Scenario: BDD-007 visitor can tell primary sources from background reading
    Given a policy has both official sources and background reading
    When the visitor opens the policy
    Then the official sources and the background reading have their own headings
    And encyclopedia links are listed only under background reading

  Scenario: BDD-012 visitor can follow related policy and topic links
    Given a policy has related policies and taxonomy terms
    When the visitor opens the policy
    Then related policies are shown with reasons
    And topic tags link to topic pages
    And the topic page lists the policy

  Scenario: BDD-014 visitor can view policy media with a text alternative
    Given a policy includes a media item
    When the visitor opens the policy
    Then the image is displayed with its alternative text
    And the visible caption is shown
    And the image loads successfully

  Scenario: BDD-015 visitor can compare equity and cost summaries
    Given a policy has equity and cost metadata
    When the visitor opens the policy
    Then the Equity and cost section is displayed
    And the equity mechanisms and cost considerations are shown
    And existing fiscal profile fields are rendered when present
