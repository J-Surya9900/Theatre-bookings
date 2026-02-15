capacity = 350
remaining_seats = capacity

total_bookings = 0
tickets_sold = 0
rejected_bookings = 0

while(remaining_seats > 0):
    tickets = int(input("Enter the number of tickets (0 to exit)"))

    if(tickets == 0):
        break

    if(tickets < 1 or tickets > 15):
        print("Booking reject - invalid number of tickets(1-15) only")
        rejected_bookings += 1
        continue

    if(tickets>remaining_seats):
        print("Booking rejected - not enough seats")
        rejected_bookings += 1
        continue

    valid_booking= True

    for i in range(tickets):
        age=int(input(f"enter the age of a person {i+1}: "))
        if age<12:
            valid_booking = False

    if not valid_booking:
        print("Booking rejected due to age limitation")
        rejected_bookings += 1
        continue

    print(f"booking confirmed - {tickets} tickets")
    total_bookings += 1
    tickets_sold += tickets
    remaining_seats -= tickets

    if(remaining_seats == 0):
        print("Theater is full.....")
        break

print("\nFinal report")
print("total bookings:", total_bookings)
print("total tickets sold:", tickets_sold)
print("rejected bookings:",rejected_bookings)
print("remaining seats:", remaining_seats)