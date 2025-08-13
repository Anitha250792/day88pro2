from django.db import models

# Create your models here.
from django.db import models
import uuid


def generate_order_id():
    return 'ORD' + uuid.uuid4().hex[:10].upper()


class Order(models.Model):
    order_id = models.CharField(max_length=20, unique=True, default=generate_order_id, editable=False)
    user_name = models.CharField(max_length=120)
    email = models.EmailField()
    total_amount = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.order_id} — {self.user_name} ({self.total_amount})"