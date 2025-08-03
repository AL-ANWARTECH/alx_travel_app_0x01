from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.decorators import action
from django.shortcuts import get_object_or_404
from .models import Listing, Booking
from .serializers import ListingSerializer, BookingSerializer
from django.utils import timezone
from datetime import datetime

class ListingViewSet(viewsets.ModelViewSet):
    """
    ViewSet for managing Listings.
    Provides CRUD operations for property listings.
    """
    queryset = Listing.objects.all()
    serializer_class = ListingSerializer
    
    def get_queryset(self):
        """Optionally filter listings by availability and property type"""
        queryset = Listing.objects.all()
        property_type = self.request.query_params.get('property_type', None)
        is_available = self.request.query_params.get('is_available', None)
        
        if property_type:
            queryset = queryset.filter(property_type=property_type)
        if is_available is not None:
            is_available = is_available.lower() == 'true'
            queryset = queryset.filter(is_available=is_available)
            
        return queryset

class BookingViewSet(viewsets.ModelViewSet):
    """
    ViewSet for managing Bookings.
    Provides CRUD operations for property bookings.
    """
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer
    
    def get_queryset(self):
        """Optionally filter bookings by user or listing"""
        queryset = Booking.objects.all()
        user_id = self.request.query_params.get('user_id', None)
        listing_id = self.request.query_params.get('listing_id', None)
        
        if user_id:
            queryset = queryset.filter(user_id=user_id)
        if listing_id:
            queryset = queryset.filter(listing_id=listing_id)
            
        return queryset
    
    def perform_create(self, serializer):
        """Calculate total price before saving"""
        listing = serializer.validated_data['listing']
        check_in = serializer.validated_data['check_in_date']
        check_out = serializer.validated_data['check_out_date']
        
        # Calculate nights
        nights = (check_out - check_in).days
        total_price = nights * listing.price_per_night
        
        serializer.save(total_price=total_price)
    
    def perform_update(self, serializer):
        """Recalculate total price if dates change"""
        instance = serializer.instance
        listing = instance.listing
        
        # Get new values or keep existing ones
        check_in = serializer.validated_data.get('check_in_date', instance.check_in_date)
        check_out = serializer.validated_data.get('check_out_date', instance.check_out_date)
        
        # Calculate nights
        nights = (check_out - check_in).days
        total_price = nights * listing.price_per_night
        
        serializer.save(total_price=total_price)