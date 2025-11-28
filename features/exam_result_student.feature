@order9
Feature: Student Exam Result Access

  Scenario: student accesses the exam result after a successful login
    Given the student is already authenticated
    When the student accesses the "/students/exams/history"
    Then the student sees the exam history
    And the student clicks an "sistem operasi" exam detail
    And the student sees the exam detail page
