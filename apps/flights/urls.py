from django.urls import path
from . import views

urlpatterns = [
    path("", views.add_route_node, name="add_node"),
    path("nth-search/", views.nth_search, name="nth_search"),
    path("longest-node/", views.longest_node_view, name="longest_node"),
    path("shortest-path/", views.shortest_path_view, name="shortest_path"),
]