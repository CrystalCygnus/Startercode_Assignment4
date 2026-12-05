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

def test_successful_booking_2():
    original_seats = 1
    ticket_count = 1
    customer2 = customer.Customer("John", 25)
    movie2 = movie.Movie("Movie2", original_seats)
    driver = testing_driver.MovieBookingDriver

    result = driver.get_ticket(customer2, movie2, ticket_count)

    assert result["success"] is True
    assert driver.purchase_message(result) == "Booking successful"
    assert driver.space_in_movie(original_seats - ticket_count, movie2)

def test_failure_underage():
    original_seats = 20
    ticket_count = 2
    customer3 = customer.Customer("Timmy", 12)
    movie3 = movie.Movie("Movie3", original_seats)
    driver = testing_driver.MovieBookingDriver

    result = driver.get_ticket(customer3, movie3, ticket_count)

    assert result["success"] is False
    assert driver.purchase_message(result) == "Customer does not meet age requirement"
    assert driver.space_in_movie(original_seats, movie3)

def test_failure_bad_ticket_count():
    original_seats = 20
    ticket_count = -1
    customer4 = customer.Customer("Jane", 25)
    movie4 = movie.Movie("Movie4", original_seats)
    driver = testing_driver.MovieBookingDriver

    result = driver.get_ticket(customer4, movie4, ticket_count)

    assert result["success"] is False
    assert driver.purchase_message(result) == "Invalid ticket quantity"
    assert driver.space_in_movie(original_seats, movie4)

def test_failure_insufficient_seats():
    original_seats = 1
    ticket_count = 2
    customer5 = customer.Customer("Jane", 25)
    movie5 = movie.Movie("Movie5", original_seats)
    driver = testing_driver.MovieBookingDriver

    result = driver.get_ticket(customer5, movie5, ticket_count)

    assert result["success"] is False
    assert driver.purchase_message(result) == "Not enough seats available"
    assert driver.space_in_movie(original_seats, movie5)

def test_failure_sold_out():
    original_seats = 0
    ticket_count = 2
    customer6 = customer.Customer("Jane", 25)
    movie6 = movie.Movie("Movie6", original_seats)
    driver = testing_driver.MovieBookingDriver

    result = driver.get_ticket(customer6, movie6, ticket_count)

    assert result["success"] is False
    assert driver.purchase_message(result) == "Movie sold out"
    assert driver.space_in_movie(original_seats, movie6)