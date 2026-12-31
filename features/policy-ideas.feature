Feature: Policy ideas
  In order to see what the community is exploring
  As a site visitor
  I want to browse ideas and connect them to policies and topics

  Scenario: BDD-013 visitor can browse ideas and see related policies and topics
    Given the policy site is available
    When the visitor opens the ideas index
    Then the ideas are listed with their statuses
    When the visitor opens an idea
    Then the page explains that it is not adopted policy
    And related policies are linked
    And a topic page links back to the idea
