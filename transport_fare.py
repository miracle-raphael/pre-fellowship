def transport_fare(fare_per_person, passengers):
    
    if passengers <=0:
       return "Invalid number of passengers. Please enter a positive number."

    total_fare = fare_per_person * passengers
    return total_fare

print(transport_fare(10, 5))
print(transport_fare(10, -5))