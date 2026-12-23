from django.db import models


class Service(models.Model):
    title = models.CharField(max_length=120)
    description = models.TextField()
    price = models.PositiveIntegerField()
    image = models.CharField(max_length=100, default='images/rod-reel.svg')

    def __str__(self):
        return self.title


class Package(models.Model):
    name = models.CharField(max_length=120)
    price = models.PositiveIntegerField()
    details = models.TextField()
    is_popular = models.BooleanField(default=False)

    def detail_lines(self):
        return [line.strip() for line in self.details.splitlines() if line.strip()]

    def __str__(self):
        return self.name


class Review(models.Model):
    name = models.CharField(max_length=100)
    rating = models.PositiveSmallIntegerField(default=5)
    comment = models.TextField()

    def __str__(self):
        return self.name


class Booking(models.Model):
    name = models.CharField(max_length=120)
    email = models.EmailField()
    phone = models.CharField(max_length=30)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name + ' - ' + self.phone
