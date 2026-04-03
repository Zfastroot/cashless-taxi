from django.db import models
from taxis.models import Taxi, DriverTaxiAssignment


class QRCodeStatus(models.TextChoices):
    ACTIVE = "active", "Active"
    EXPIRED = "expired", "Expired"
    DISABLED = "disabled", "Disabled"


class QRCode(models.Model):
    code_value = models.CharField(max_length=255, unique=True)
    taxi = models.ForeignKey(
        Taxi,
        on_delete=models.PROTECT,
        related_name="qr_codes"
    )
    assignment = models.ForeignKey(
        DriverTaxiAssignment,
        on_delete=models.PROTECT,
        related_name="qr_codes",
        null=True,
        blank=True
    )
    status = models.CharField(
        max_length=20,
        choices=QRCodeStatus.choices,
        default=QRCodeStatus.ACTIVE
    )
    expires_at = models.DateTimeField(null=True, blank=True)
    generated_at = models.DateTimeField(auto_now_add=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-generated_at"]
        indexes = [
            models.Index(fields=["code_value"]),
            models.Index(fields=["taxi"]),
            models.Index(fields=["assignment"]),
            models.Index(fields=["status"]),
        ]

    def __str__(self):
        return f"QR {self.code_value} - {self.status}"