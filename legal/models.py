from django.db import models

# Create your models here.
class user(models.Model):
    name = models.TextField(max_length=255)
    email = models.TextField(max_length=255)
    phone = models.TextField(max_length=255)
    password = models.TextField(max_length=255)
    created_at = models.DateField(auto_now_add=True)


class Product(models.Model):
    product_name = models.CharField(max_length=255, blank=True,null=True)
    brand = models.CharField(max_length=255, blank=True,null=True)
    manufacturer = models.CharField(max_length=255, blank=True,null=True)
    user_email = models.CharField(max_length=255, blank=True,null=True)

    manufacturing_date = models.TextField(max_length=255, blank=True,null=True)
    expiry_date = models.TextField(max_length=255, blank=True,null=True)

    batch_number = models.CharField(max_length=100, blank=True,null=True)

    mrp = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True
    )

    net_weight = models.CharField(max_length=100, blank=True,null=True)
    ingredients = models.TextField(blank=True,null=True)

    product_image = models.ImageField(upload_to="products/")

    extracted_text = models.TextField(blank=True,null=True)

    ocr_status = models.CharField(
        max_length=20,
        choices=[
            ("pending", "Pending"),
            ("completed", "Completed"),
            ("failed", "Failed"),
        ],
        default="pending"
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now_add=True)
    compliance_score = models.DecimalField(
    max_digits=5,
    decimal_places=2,
    null=True,
    blank=True
    )

    compliance_issues = models.TextField(
    blank=True,
    default=""
    )

    compliance_checks = models.TextField(
    blank=True,
    default=""
    )

    verification_date = models.DateTimeField(
    null=True,
    blank=True
    )

    compliance_status = models.CharField(
    max_length=30,
    choices=[
        ("compliant", "Compliant"),
        ("non_compliant", "Non-Compliant"),
        ("review", "Needs Review"),
    ],
    default="review"
    )   

class admin(models.Model):
    email = models.CharField(max_length=100)
    password = models.CharField(max_length=100)