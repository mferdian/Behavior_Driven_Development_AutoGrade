@order7
Feature: Lecturer Dashboard Access

  Scenario: lecturer accesses the dashboard after a successful login
    Given the lecturer is already authenticated
    When the lecturer accesses the "/teachers/dashboard"
    Then the system displays lecturer the dashboard
    And the lecturer opens the class dropdown
    And the lecturer selects the "Sistem Operasi" class