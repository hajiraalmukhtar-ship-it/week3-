# Display welcome message
print("Kia Ora, this is a parking meter")

# Set parking time
ParkTime = 4  # hours

# Define rates
rate_first_3_hours = 4  # $4 per hour for first 3 hours
rate_after_3_hours = 2  # $2 per hour after 3 hours

# Calculate cost
if ParkTime <= 3:
    cost = ParkTime * rate_first_3_hours
else:
    cost = (3 * rate_first_3_hours) + ((ParkTime - 3) * rate_after_3_hours)

# Display result
print(f"Parking time: {ParkTime} hours")
print(f"Total cost: ${cost}")