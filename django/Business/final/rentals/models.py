from django.db import models


class Service(models.Model):
    title = models.CharField(max_length=120)
    description = models.TextField()
    price = models.PositiveIntegerField(help_text='Price in PKR')
    unit = models.CharField(max_length=40, default='per day')
    image = models.CharField(
        max_length=100,
        default='images/rod-reel.svg',
        help_text='Static path e.g. images/rod-reel.svg',
    )
    alt_text = models.CharField(max_length=160)
    is_active = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', 'id']

    def __str__(self):
        return f'{self.title} (Rs. {self.price:,})'


class Package(models.Model):
    name = models.CharField(max_length=120)
    subtitle = models.CharField(max_length=160, blank=True)
    price = models.PositiveIntegerField(help_text='Price in PKR')
    duration = models.CharField(max_length=60, default='Full Day')
    features = models.TextField(help_text='One feature per line')
    is_popular = models.BooleanField(default=False)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', 'id']

    def feature_list(self):
        return [line.strip() for line in self.features.splitlines() if line.strip()]

    def __str__(self):
        return f'{self.name} - Rs. {self.price:,}'


class Review(models.Model):
    RATING_CHOICES = [
        (5, '5 / 5'),
        (4, '4 / 5'),
        (3, '3 / 5'),
        (2, '2 / 5'),
        (1, '1 / 5'),
    ]
    customer_name = models.CharField(max_length=100)
    location = models.CharField(max_length=100, default='Bahawalpur')
    rating = models.PositiveSmallIntegerField(choices=RATING_CHOICES, default=5)
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at', '-id']

    def stars_display(self):
        return '★' * self.rating + '☆' * (5 - self.rating)

    def __str__(self):
        return f'{self.customer_name} ({self.rating}/5)'


class Booking(models.Model):
    STATUS_CHOICES = [
        ('new', 'New Request'),
        ('confirmed', 'Confirmed'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    ]
    name = models.CharField(max_length=120)
    email = models.EmailField()
    phone = models.CharField(max_length=30)
    selected_package = models.CharField(max_length=120, blank=True)
    preferred_date = models.DateField(null=True, blank=True)
    message = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='new')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.name} - {self.phone} ({self.get_status_display()})'
