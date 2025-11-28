@order8
Feature: Lecturer Exam Result Access

  Scenario: lecturer accesses the exam result after a successful login
    Given the lecturer is already authenticated
    When the lecturer accesses the "/teachers/results"
    Then the system displays lecturer the exam results
    And the lecturer opens the class dropdown
    And the lecturer selects the "Sistem Operasi" class
