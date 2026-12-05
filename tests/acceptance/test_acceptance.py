from movie_booking import booking_system, customer, movie, testing_driver

def test_successful_booking_1():
    original_seats = 20
    ticket_count = 2
    customer1 = customer.Customer("John", 25)
    movie1 = movie.Movie("Movie1", original_seats)
    driver = testing_driver.MovieBookingDriver

    result = driver.get_ticket(customer1, movie1, ticket_count)

    assert result["success"] is True
    assert driver.purchase_message(result) == "Booking successful"
    assert driver.space_in_movie(original_seats - ticket_count, movie1)

