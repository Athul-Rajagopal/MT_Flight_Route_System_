from django.shortcuts import render
from django.views.decorators.http import require_http_methods
from .models import Route, RouteNode
from .forms import *
from .utils import *

@require_http_methods(["GET","POST"])
def add_route_node(request):
    msg = None
    if request.method == "POST":
        form = AddRouteForm(request.POST)
        if form.is_valid():
            rn = form.cleaned_data
            route_name = rn["route_name"]
            route, _ = Route.objects.get_or_create(name=route_name)
            # ensure uniqueness of position within route
            RouteNode.objects.update_or_create(
                route=route,
                position=rn["position"],
                defaults={
                    "airport_code": rn["airport_code"].upper(),
                    "duration_to_next": rn.get("duration_to_next") or None,
                }
            )
            msg = "Saved"
            form = AddRouteForm()  # reset
    else:
        form = AddRouteForm()
    return render(request, "flights/add_route_node.html", {"form": form, "msg": msg})

@require_http_methods(["GET","POST"])
def nth_search(request):
    result, error = None, None
    if request.method == "POST":
        form = NthSearchForm(request.POST)
        if form.is_valid():
            r = form.cleaned_data
            target, err = get_nth_node(r["route_name"], r["airport_code"], r["n"], r["direction"])
            if err:
                error = err
            else:
                result = target
    else:
        form = NthSearchForm()
    return render(request, "flights/nth_search.html", {"form": form, "result": result, "error": error})

@require_http_methods(["GET"])
def longest_node_view(request):
    route_name = request.GET.get("route")
    node = None
    error = None
    if route_name:
        node, error = get_longest_node(route_name)
    return render(request, "flights/longest_node.html", {"node": node, "error": error, "route_name": route_name})

@require_http_methods(["GET","POST"])
def shortest_path_view(request):
    path = None
    distance = None
    error = None
    if request.method == "POST":
        form = ShortestPathForm(request.POST)
        if form.is_valid():
            start = form.cleaned_data["start"]
            end = form.cleaned_data["end"]
            distance, path, error = shortest_path_between(start, end)
    else:
        form = ShortestPathForm()
    return render(request, "flights/shortest_path.html", {"form": form, "distance": distance, "path": path, "error": error})
