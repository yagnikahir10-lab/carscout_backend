from django.db import models
from core.models import User
from django.conf import settings

# Create your models here.
class Car(models.Model):

    # ================================
    # STATUS
    # ================================

    STATUS_CHOICES = [
        ('Available', 'Available'),
        ('Sold', 'Sold'),
        ('Pending', 'Pending'),
    ]


    # ================================
    # BASIC CHOICES
    # ================================

    CATEGORY_CHOICES = [
        ('New', 'New'),
        ('Used', 'Used'),
    ]

    OWNER_CHOICES = [
        ('1st Owner', '1st Owner'),
        ('2nd Owner', '2nd Owner'),
        ('3rd Owner', '3rd Owner'),
        ('4+ Owner', '4+ Owner'),
    ]

    BODY_TYPE_CHOICES = [
        ('Hatchback', 'Hatchback'),
        ('Sedan', 'Sedan'),
        ('SUV', 'SUV'),
        ('MUV', 'MUV'),
        ('Coupe', 'Coupe'),
        ('Convertible', 'Convertible'),
        ('Pickup', 'Pickup'),
        ('Van', 'Van'),
    ]

    MAKER_CHOICES = [
        ('Maruti Suzuki', 'Maruti Suzuki'),
        ('Hyundai', 'Hyundai'),
        ('Tata', 'Tata Motors'),
        ('Mahindra', 'Mahindra'),
        ('Kia', 'Kia'),
        ('Toyota', 'Toyota'),
        ('Honda', 'Honda'),
        ('Skoda', 'Skoda'),
        ('Volkswagen', 'Volkswagen'),
        ('Renault', 'Renault'),
        ('Nissan', 'Nissan'),
        ('Citroen', 'Citroën'),
        ('MG', 'MG Motor'),
        ('Jeep', 'Jeep'),
        ('Mercedes-Benz', 'Mercedes-Benz'),
        ('BMW', 'BMW'),
        ('Audi', 'Audi'),
        ('Volvo', 'Volvo'),
        ('Lexus', 'Lexus'),
        ('Land Rover', 'Land Rover'),
        ('Porsche', 'Porsche'),
    ]

    FUEL_CHOICES = [
        ('Petrol', 'Petrol'),
        ('Diesel', 'Diesel'),
        ('CNG', 'CNG'),
        ('Electric', 'Electric'),
        ('Hybrid', 'Hybrid'),
        ('LPG', 'LPG'),
    ]

    TRANSMISSION_CHOICES = [
        ('Manual', 'Manual'),
        ('Automatic', 'Automatic'),
        ('CVT', 'CVT'),
        ('Semi-Automatic', 'Semi-Automatic'),
        ('Dual-Clutch', 'Dual-Clutch'),
    ]

    STATE_CHOICES = [
        ('GJ', 'Gujarat'),
        ('MH', 'Maharashtra'),
        ('RJ', 'Rajasthan'),
        ('DL', 'Delhi'),
        ('UP', 'Uttar Pradesh'),
        ('MP', 'Madhya Pradesh'),
        ('KA', 'Karnataka'),
        ('TN', 'Tamil Nadu'),
        ('KL', 'Kerala'),
        ('PB', 'Punjab'),
        ('HR', 'Haryana'),
        ('WB', 'West Bengal'),
        ('AP', 'Andhra Pradesh'),
        ('TS', 'Telangana'),
        ('BR', 'Bihar'),
        ('JH', 'Jharkhand'),
        ('OR', 'Odisha'),
        ('AS', 'Assam'),
        ('HP', 'Himachal Pradesh'),
        ('UK', 'Uttarakhand'),
    ]


    # ================================
    # RELATIONSHIP
    # ================================

    seller = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='cars'
    )


    # ================================
    # BASIC CAR INFO
    # ================================

    maker = models.CharField(max_length=50, choices=MAKER_CHOICES)
    model = models.CharField(max_length=50)

    category = models.CharField(
        max_length=10,
        choices=CATEGORY_CHOICES
    )

    year = models.PositiveIntegerField()

    registration_state = models.CharField(
        max_length=20,
        choices=STATE_CHOICES
    )

    registration_year = models.PositiveIntegerField(
        null=True,
        blank=True
    )

    rto_city = models.CharField(
        max_length=50,
        null=True,
        blank=True
    )

    seller_city = models.CharField(
        max_length=50,
        null=True,
        blank=True
    )

    wishlist = models.ManyToManyField(
        settings.AUTH_USER_MODEL,
        blank=True,
        related_name="wishlist_cars"
    )


    # ================================
    # PRICE & PERFORMANCE
    # ================================

    price = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    price_negotiable = models.BooleanField(default=False)

    mileage = models.PositiveIntegerField()

    fuel_type = models.CharField(
        max_length=20,
        choices=FUEL_CHOICES
    )

    transmission = models.CharField(
        max_length=20,
        choices=TRANSMISSION_CHOICES
    )

    color = models.CharField(max_length=30)


    # ================================
    # ENGINE SPECIFICATIONS
    # ================================

    engine_displacement = models.PositiveIntegerField(
        null=True,
        blank=True,
        help_text="Engine displacement in CC"
    )

    number_of_cylinders = models.PositiveIntegerField(
        null=True,
        blank=True
    )

    max_power = models.CharField(
        max_length=50,
        null=True,
        blank=True
    )

    torque = models.CharField(
        max_length=50,
        null=True,
        blank=True
    )


    # ================================
    # CAPACITY DETAILS
    # ================================

    seating_capacity = models.PositiveIntegerField(
        null=True,
        blank=True
    )

    boot_space = models.PositiveIntegerField(
        null=True,
        blank=True
    )

    fuel_tank_capacity = models.PositiveIntegerField(
        null=True,
        blank=True
    )


    # ================================
    # BODY DETAILS
    # ================================

    body_type = models.CharField(
        max_length=30,
        choices=BODY_TYPE_CHOICES,
        null=True,
        blank=True
    )

    ground_clearance = models.PositiveIntegerField(
        null=True,
        blank=True
    )


    # ================================
    # SAFETY & FEATURES
    # ================================

    airbags = models.PositiveIntegerField(
        null=True,
        blank=True
    )

    abs_available = models.BooleanField(default=False)

    sunroof = models.BooleanField(default=False)

    alloy_wheels = models.BooleanField(default=False)

    infotainment_screen_size = models.DecimalField(
        max_digits=4,
        decimal_places=1,
        null=True,
        blank=True
    )


    # ================================
    # OWNERSHIP DETAILS
    # ================================

    ownership = models.CharField(
        max_length=20,
        choices=OWNER_CHOICES,
        null=True,
        blank=True
    )

    number_of_keys = models.PositiveIntegerField(
        null=True,
        blank=True
    )


    # ================================
    # SERVICE & INSURANCE
    # ================================

    service_history_available = models.BooleanField(default=False)

    accidental_history = models.BooleanField(default=False)

    insurance_valid_till = models.DateField(
        null=True,
        blank=True
    )


    # ================================
    # WARRANTY & EMI
    # ================================

    emi_available = models.BooleanField(default=False)

    warranty_available = models.BooleanField(default=False)

    warranty_months = models.PositiveIntegerField(
        null=True,
        blank=True
    )


    # ================================
    # STATUS & META
    # ================================

    status = models.CharField(
        max_length=15,
        choices=STATUS_CHOICES,
        default='Available'
    )

    description = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)


    class Meta:
        ordering = ['-created_at']


    def __str__(self):
        return f"{self.maker} {self.model} ({self.year})"
    
    
class CarImage(models.Model):

    car = models.ForeignKey(
        Car,
        on_delete=models.CASCADE,
        related_name='images'
    )

    image = models.ImageField(
        upload_to='car_images/'
    )

    is_primary = models.BooleanField(
        default=False,
        help_text="Main display image"
    )

    uploaded_at = models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return f"Image for {self.car.maker} {self.car.model}"
    
    
class ChatMessage(models.Model):

    sender = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="sent_messages"
    )

    receiver = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="received_messages"
    )

    car = models.ForeignKey(
        "Car",
        on_delete=models.CASCADE,
        related_name="messages"
    )

    message = models.TextField()

    timestamp = models.DateTimeField(
        auto_now_add=True
    )    

from django.conf import settings


class TestRide(models.Model):

    STATUS_CHOICES = [

        ("Pending", "Pending"),
        ("Approved", "Approved"),
        ("Rejected", "Rejected")

    ]

    car = models.ForeignKey(
        "Car",
        on_delete=models.CASCADE
    )

    buyer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        related_name="test_rides_booked",
        on_delete=models.CASCADE
    )

    seller = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        related_name="test_ride_requests",
        on_delete=models.CASCADE
    )

    ride_date = models.DateField()

    ride_time = models.TimeField()

    message = models.TextField(
        blank=True,
        null=True
    )

    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,
        default="Pending"
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )


    def __str__(self):

        return f"{self.car} - {self.buyer}"    
    
from django.conf import settings


class Conversation(models.Model):

    buyer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        related_name="buyer_conversations",
        on_delete=models.CASCADE
    )

    seller = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        related_name="seller_conversations",
        on_delete=models.CASCADE
    )

    car = models.ForeignKey(
        "Car",
        on_delete=models.CASCADE
    )

    created_at = models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return f"{self.car} chat"    
    
class Message(models.Model):

    conversation = models.ForeignKey(
        Conversation,
        related_name="messages",
        on_delete=models.CASCADE
    )

    sender = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    text = models.TextField()

    timestamp = models.DateTimeField(auto_now_add=True)

    is_read = models.BooleanField(default=False)


    def __str__(self):
        return f"{self.sender.email} message"    