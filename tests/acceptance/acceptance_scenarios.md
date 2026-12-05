Feature: Movie Ticket Booking
Scenario: Successful booking 1
Given a movie has 20 seats
And a customer is 25 years old
When 2 tickets are booked
Then booking succeeds

Scenario: Succesful booking 2
Given a movie has 1 seat
and a customer is 21 years old
when 1 ticket is booked
then booking succeeds
and the movie is sold out

Scenario: Underage customer
Given a movie has 20 seats
and a customer is 12 years old
when 2 tickets are booked
then booking fails

Scenario: Invalid ticket quantity
Given a movie has 20 seats
and a customer is 25 years old
when -1 tickets are booked
then booking fails

Scenario: Insufficient seats
Given a movie has 1 seats
and a customer is 25 years old
when 2 tickets are booked
then booking fails

Scenario: Movie sold out
Given a movie has 1 seats
and a customer is 25 years old
when 1 ticket is booked
then booking fails