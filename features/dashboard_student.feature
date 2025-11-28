@order5
Feature: Student Dashboard Access

  Scenario: Student accesses the dashboard after a successful login
    Given the student is already authenticated
    When the student accesses the "/students/dashboard"
    Then the system displays student the dashboard
    And shows the student’s exam results