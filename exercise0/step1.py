import json
from pathlib import Path

# Load hotel data from JSON
hotels_file = Path("bookings-db/output_files/hotels/hotels.json")
with open(hotels_file, 'r', encoding='utf-8') as f:
    hotels_data = json.load(f)

# Load hotel details markdown
hotel_details_file = Path("bookings-db/output_files/hotels/hotel_details.md")
with open(hotel_details_file, 'r', encoding='utf-8') as f:
    hotel_details_text = f.read()

if __name__ == "__main__":
    data_to_read = input("What data to read? (hotels/hotel_details): ")
    if data_to_read == "hotels":
        print(json.dumps(hotels_data, indent=2))
    elif data_to_read == "hotel_details":
        print(hotel_details_text)
    else:
        print("Invalid option. Please choose 'hotels' or 'hotel_details'.")
