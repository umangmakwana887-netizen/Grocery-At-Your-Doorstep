from django.db import models
from order.models import Order
class Payment(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, null=True, blank=True)
    is_paid = models.BooleanField(default=False)
    txn_id = models.CharField(max_length=20, blank=True, null=True)
    paid_at = models.DateTimeField(null=True, blank=True)