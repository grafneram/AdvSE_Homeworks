Feature: Movie booking system

  Scenario: User books a seat
    Given a movie exists
    And a seat exists
    And a user exists
    When the user books the seat
    Then the booking should be created
