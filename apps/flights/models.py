from django.db import models

# storing flight routes
class Route(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name
    

# storing route relations
class RouteNode(models.Model):
    route = models.ForeignKey(Route, related_name="nodes", on_delete=models.CASCADE)
    airport_code = models.CharField(max_length=10)
    position = models.PositiveIntegerField(help_text="Order index in the route (1-based)")
    duration_to_next = models.PositiveIntegerField(null=True, blank=True)

    class Meta:
        unique_together = ("route", "position")
        ordering = ["route", "position"]

    def __str__(self):
        return f"{self.route.name}: {self.position} - {self.airport_code} ({self.duration_to_next}m)"
