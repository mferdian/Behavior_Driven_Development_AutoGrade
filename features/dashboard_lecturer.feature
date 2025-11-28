@order6
Feature: Lecturer Dashboard Access

  Scenario: lecturer accesses the dashboard after a successful login
    Given the lecturer is already authenticated
    When the lecturer accesses the "/teachers/dashboard"
    Then the system displays lecturer the dashboard
    And shows the all student’s exam results
