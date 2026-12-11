class Flight:
    def __init__(self, flight_number,destination,total_seats):
        self.flight_number = flight_number
        self.destination = destination
        self.total_seats = total_seats
        self.booked_seats = 0
    def book_seat(self):
        if self.booked_seats < self.total_seats:
            self.booked_seats += 1
            print("Seat booked successfully:", self.booked_seats)
        else:
            print("sorry! No available seats to book.")
    def cancel_seat(self):
        return self.total_seats - self.booked_seats
    
    def display_details(self):
        print("Flight Number: ", self.flight_number)
        print("Destination: ", self.destination)
        print("Total Seats: ", self.total_seats)
        print("Booked Seats: ", self.booked_seats)
        print("Available Seats: ", self.cancel_seat())

flight = Flight("AI-202", "New York", 100)
flight.display_details()
flight.book_seat()
flight.book_seat() 
flight.display_details()