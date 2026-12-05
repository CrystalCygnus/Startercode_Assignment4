from movie_booking import booking_system

class MovieBookingDriver:
    def __init__(self, book_ticket):
        self.book_ticket = book_ticket

    def get_ticket(customer, movie, ticket_count):
        bookingSystem = booking_system.BookingSystem
        return bookingSystem.book_ticket(bookingSystem, customer, movie, ticket_count)

    def space_in_movie(tickets, movie):
        return tickets <= movie.available_seats

    def purchase_message(result):
        return result["message"]