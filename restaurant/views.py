from rest_framework import viewsets, permissions
from .models import MenuItem, Booking
from .serializers import MenuItemSerializer, BookingSerializer

class MenuItemViewSet(viewsets.ModelViewSet):
    queryset = MenuItem.objects.all().order_by("id")
    serializer_class = MenuItemSerializer
    permission_classes = [permissions.AllowAny]  # menu is public

class BookingViewSet(viewsets.ModelViewSet):
    queryset = Booking.objects.all().order_by("-booking_date")
    serializer_class = BookingSerializer
    permission_classes = [permissions.IsAuthenticated]  # protected

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
