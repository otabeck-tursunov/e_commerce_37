from django.core.validators import MinValueValidator, MaxValueValidator
from django.db import models
from django.utils.text import slugify
from django.contrib.auth import get_user_model

User = get_user_model()


class Category(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(max_length=100, unique=True, blank=True, null=True)
    image = models.ImageField(upload_to='images/category/', blank=True, null=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.name)
            slug = base_slug

            counter = 1
            while Category.objects.filter(slug=slug).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1

            self.slug = slug
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


def subcategory_image_path(instance, filename):
    return f"images/{instance.category.slug}/sub-category/{filename}"


class SubCategory(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(max_length=100, unique=True, blank=True, null=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    image = models.ImageField(upload_to=subcategory_image_path, blank=True, null=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.name)
            slug = base_slug

            counter = 1
            while SubCategory.objects.filter(slug=slug).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1

            self.slug = slug
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class Brand(models.Model):
    name = models.CharField(max_length=100)
    logo = models.ImageField(upload_to='images/brand/', blank=True, null=True)

    def __str__(self):
        return self.name


class Seller(models.Model):
    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to='images/seller/', blank=True, null=True)

    def __str__(self):
        return self.name


class Product(models.Model):
    name = models.CharField(max_length=255)
    slug = models.SlugField(max_length=255, unique=True, blank=True, null=True)
    details = models.TextField(blank=True, null=True)
    price = models.FloatField()
    brand = models.ForeignKey(Brand, on_delete=models.SET_NULL, blank=True, null=True)
    sub_category = models.ForeignKey(SubCategory, on_delete=models.SET_NULL, blank=True, null=True)
    seller = models.ForeignKey(Seller, on_delete=models.SET_NULL, blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.name)
            slug = base_slug

            counter = 1
            while Product.objects.filter(slug=slug).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1

            self.slug = slug
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


def media_image_path(instance, filename):
    return f"images/{instance.product.slug}/media/{filename}"


class Media(models.Model):
    image = models.ImageField(upload_to='media/')
    main = models.BooleanField(default=False)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)

    def __str__(self):
        return f"Image of {self.product.name}"


class Property(models.Model):
    name = models.CharField(max_length=255)
    value = models.CharField(max_length=255)

    product = models.ForeignKey(Product, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.name} -- {self.value}"


class Variant(models.Model):
    name = models.CharField(max_length=255)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.name} of {self.product}"


class Option(models.Model):
    name = models.CharField(max_length=255)
    image = models.ImageField(upload_to='images/option/', blank=True, null=True)
    variant = models.ForeignKey(Variant, on_delete=models.SET_NULL, blank=True, null=True)

    def __str__(self):
        return f"{self.name} of {self.variant.name}"


class Discount(models.Model):
    sale = models.FloatField(validators=[MinValueValidator(0)])
    percentage = models.FloatField(validators=[MinValueValidator(0), MaxValueValidator(100)])
    start_date = models.DateField()
    end_date = models.DateField(blank=True, null=True)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Discount {self.percentage}% of {self.product}"


class Review(models.Model):
    text = models.TextField(blank=True, null=True)
    rate = models.PositiveSmallIntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.SET_NULL, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.text}"


class Favorite(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user}: {self.product}"


class CartItem(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    discount = models.ForeignKey(Discount, on_delete=models.SET_NULL, blank=True, null=True)
    amount = models.PositiveSmallIntegerField(validators=[MinValueValidator(1), MaxValueValidator(100)])
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user}: {self.product}"


class Order(models.Model):
    class STATUS(models.TextChoices):
        PENDING = "PENDING", "PENDING"
        PREPARING = "PREPARING", "PREPARING"
        DELIVERING = "DELIVERING", "DELIVERING"
        DELIVERED = "DELIVERED", "DELIVERED"

    class DELIVERY(models.TextChoices):
        STANDARD = "STANDARD", "STANDARD"
        FAST = "FAST", "FAST"

    class PAYMENT(models.TextChoices):
        CASH = "CASH", "CASH"
        CARD = "CARD", "CARD"

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    phone_number = models.CharField(max_length=20)
    address = models.TextField()
    total_price = models.FloatField(validators=[MinValueValidator(0)])
    status = models.CharField(max_length=50, choices=STATUS.choices, default=STATUS.PENDING)
    delivery_type = models.CharField(max_length=50, choices=DELIVERY.choices, default=DELIVERY.STANDARD)
    payment_type = models.CharField(max_length=50, choices=PAYMENT.choices, default=PAYMENT.CASH)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Order ID: {self.id} of {self.user}"


class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.SET_NULL, blank=True, null=True)
    amount = models.PositiveSmallIntegerField(validators=[MinValueValidator(1), MaxValueValidator(100)])
    discount = models.ForeignKey(Discount, on_delete=models.SET_NULL, blank=True, null=True)

    def __str__(self):
        return f"ID: {self.order.id}. Product: {self.product}"


class Ad(models.Model):
    title = models.CharField(max_length=255)
    cover = models.ImageField(upload_to='images/cover/', blank=True, null=True)
    details = models.TextField(blank=True, null=True)
    url = models.URLField(blank=True, null=True)
    active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title}"


class Notification(models.Model):
    title = models.CharField(max_length=255)
    details = models.TextField(blank=True, null=True)
    cover = models.ImageField(upload_to='images/notification/', blank=True, null=True)
    seen = models.BooleanField(default=False)
    url = models.URLField(blank=True, null=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title}"
