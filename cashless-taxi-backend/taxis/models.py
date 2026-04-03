from django.conf import settings
from django.db import models
from django.db.models import Q
from drivers.models import DriverProfile


class TaxiStatus(models.TextChoices):
    ACTIVE = "active", "Active"
    INACTIVE = "inactive", "Inactive"
    MAINTENANCE = "maintenance", "Maintenance"


class Taxi(models.Model):
    registration_number = models.CharField(max_length=50, unique=True)
    taxi_code = models.CharField(max_length=50, unique=True)
    brand = models.CharField(max_length=100, blank=True, null=True)
    model = models.CharField(max_length=100, blank=True, null=True)
    color = models.CharField(max_length=50, blank=True, null=True)
    year = models.PositiveIntegerField(blank=True, null=True)
    status = models.CharField(
        max_length=20,
        choices=TaxiStatus.choices,
        default=TaxiStatus.ACTIVE
    )
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="created_taxis"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]
        indexes = [
            models.Index(fields=["registration_number"]),
            models.Index(fields=["taxi_code"]),
            models.Index(fields=["status"]),
        ]

    def __str__(self):
        return f"{self.registration_number} - {self.taxi_code}"


class AssignmentType(models.TextChoices):
    PERMANENT = "permanent", "Permanent"
    SHIFT_BASED = "shift_based", "Shift Based"


class DriverTaxiAssignment(models.Model):
    driver = models.ForeignKey(
        DriverProfile,
        on_delete=models.PROTECT,
        related_name="taxi_assignments"
    )
    taxi = models.ForeignKey(
        Taxi,
        on_delete=models.PROTECT,
        related_name="driver_assignments"
    )
    assignment_type = models.CharField(
        max_length=20,
        choices=AssignmentType.choices,
        default=AssignmentType.SHIFT_BASED
    )
    start_time = models.DateTimeField()
    end_time = models.DateTimeField(blank=True, null=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-start_time"]
        constraints = [
            models.CheckConstraint(
            condition=Q(end_time__isnull=True) | Q(end_time__gt=models.F("start_time")),
            name="assignment_end_time_after_start_time",
            ),
            models.UniqueConstraint(
                fields=["driver"],
                condition=Q(is_active=True),
                name="unique_active_assignment_per_driver",
            ),
            models.UniqueConstraint(
                fields=["taxi"],
                condition=Q(is_active=True),
                name="unique_active_assignment_per_taxi",
            ),
        ]
        indexes = [
            models.Index(fields=["driver", "is_active"]),
            models.Index(fields=["taxi", "is_active"]),
            models.Index(fields=["start_time"]),
        ]

    def __str__(self):
        return f"{self.driver.user.full_name} -> {self.taxi.registration_number}"