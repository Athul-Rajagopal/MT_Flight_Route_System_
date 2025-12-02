from django import forms
from .models import Route, RouteNode

class AddRouteForm(forms.Form):
    route_name = forms.CharField(max_length=100)
    airport_code = forms.CharField(max_length=10)
    position = forms.IntegerField(min_value=1)
    duration_to_next = forms.IntegerField(min_value=0, required=False, help_text="Duration in minutes to the next airport (optional)")

    def clean_route_name(self):
        return self.cleaned_data["route_name"].strip().upper()

    def clean_airport_code(self):
        return self.cleaned_data["airport_code"].strip().upper()

class NthSearchForm(forms.Form):
    route_name = forms.CharField(max_length=100)
    airport_code = forms.CharField(max_length=10)
    n = forms.IntegerField(min_value=1)
    direction = forms.ChoiceField(choices=(("left","Left"), ("right","Right")))

class ShortestPathForm(forms.Form):
    start = forms.CharField(max_length=10)
    end = forms.CharField(max_length=10)
