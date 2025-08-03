# ALX Travel App - Milestone 1

## Overview
This milestone focuses on defining database models, creating serializers for API data representation, and implementing a management command to seed the database with sample data.

## Features Implemented
- **Database Models**: Listing, Booking, and Review models with proper relationships
- **Serializers**: REST API serializers for Listing and Booking models
- **Database Seeder**: Management command to populate the database with sample data

## Models

### Listing
- Title, description, property type, price per night
- Location, guest capacity, bedrooms, bathrooms
- Amenities and availability status

### Booking
- Foreign key relationship with Listing and User
- Check-in/check-out dates, guest count
- Total price calculation and booking status

### Review
- Foreign key relationship with Listing and User
- Rating (1-5 stars) and comment
- Unique constraint to prevent duplicate reviews

## Setup Instructions

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
# ALX Travel App - Milestone 2

## Overview
This milestone focuses on building API views to manage listings and bookings using Django REST Framework ViewSets, and ensuring the endpoints are documented with Swagger.

## Features Implemented
- **API ViewSets**: CRUD operations for Listing and Booking models
- **RESTful Endpoints**: Following REST conventions under `/api/`
- **Swagger Documentation**: Automatic API documentation at `/swagger/`
- **Filtering**: Query parameters for filtering listings and bookings

## API Endpoints

### Listings
- `GET /api/listings/` - List all listings (with filtering options)
- `POST /api/listings/` - Create a new listing
- `GET /api/listings/{id}/` - Retrieve a specific listing
- `PUT /api/listings/{id}/` - Update a specific listing
- `PATCH /api/listings/{id}/` - Partially update a specific listing
- `DELETE /api/listings/{id}/` - Delete a specific listing

### Bookings
- `GET /api/bookings/` - List all bookings (with filtering options)
- `POST /api/bookings/` - Create a new booking (total price calculated automatically)
- `GET /api/bookings/{id}/` - Retrieve a specific booking
- `PUT /api/bookings/{id}/` - Update a specific booking (total price recalculated)
- `PATCH /api/bookings/{id}/` - Partially update a specific booking
- `DELETE /api/bookings/{id}/` - Delete a specific booking

## Filtering Options

### Listings
- `property_type` - Filter by property type (house, apartment, villa, cabin, hotel)
- `is_available` - Filter by availability (true/false)

Example: `GET /api/listings/?property_type=house&is_available=true`

### Bookings
- `user_id` - Filter by user ID
- `listing_id` - Filter by listing ID

Example: `GET /api/bookings/?user_id=1`

## Setup Instructions

1. Install dependencies:
   ```bash
   pip install -r requirements.txt

Get all listings:
curl -X GET http://127.0.0.1:8000/api/listings/

Create a new listing:
curl -X POST http://127.0.0.1:8000/api/listings/ \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Test Listing",
    "description": "A beautiful test property",
    "property_type": "house",
    "price_per_night": "150.00",
    "location": "Test City",
    "max_guests": 4,
    "bedrooms": 2,
    "bathrooms": 1,
    "amenities": "WiFi, Parking"
  }'

Create a new booking:
curl -X POST http://127.0.0.1:8000/api/bookings/ \
  -H "Content-Type: application/json" \
  -d '{
    "listing": 1,
    "user": 1,
    "check_in_date": "2024-12-01",
    "check_out_date": "2024-12-05",
    "guests": 2,
    "status": "pending"
  }'