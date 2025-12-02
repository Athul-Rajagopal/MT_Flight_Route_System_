# ✈️ Flight Route System – README

A simple Django application for defining flight routes (as linear ordered nodes) and performing searches such as:

- Add nodes to a route  
- Find the **Nth node** left/right of an airport  
- Find the **shortest path** (based on total duration)  
- Find the **longest path**  
- Explore routes and nodes visually through simple HTML forms  

This project is intended as a clean backend coding test built using **Django**, **Dijkstra-style search**, and **ordered positional route nodes**.

---

# 📦 Installation Guide

### 1. Clone the repository
```sh
git clone https://github.com/Athul-Rajagopal/MT_Flight_Route_System_.git
cd flight_routes_system
```

### 2. Create and activate a virtual environment
```sh
python -m venv env
source env/bin/activate            # macOS/Linux
env\\Scripts\\activate             # Windows
```

### 3. Install requirements
```
pip install -r requirements.txt
```

### 4. Add Environment Variables
Create a .env file inside your project root:
```sh
SECRET_KEY=django-insecure-temp-secret-key
```

### 5. Apply migrations
```sh
python manage.py makemigrations
python manage.py migrate
```

### 6. Run the development server
```sh
python manage.py runserver
```

# 🗂 Project Structure
```sh

project_root/
│
├── manage.py
├── .env
│
├── myproject/
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── __init__.py
│
└── apps/
    ├── __init__.py
    └── flights/
        ├── models.py
        ├── forms.py
        ├── views.py
        ├── urls.py
        ├── templates/flights/*.html
        └── apps.py
```

# ✈️ Data Model Explanation

## **Route**
Represents a complete flight route (e.g., `ROUTE1`, `ROUTE2`).

A `Route` is simply a container for a sequence of ordered nodes.

---

## **RouteNode**
Each `RouteNode` represents **one position** within a route.

### **Fields**
- **position** — integer index (1, 2, 3…)
- **airport_code** — airport label (`A`, `B`, `C`…)
- **duration_to_next** — time (in minutes) to reach the next node.  
  Can be `None` for the final node.
- **route** — ForeignKey linking to a `Route`


# 📝 User Guide – How to Use the Forms

---

## 1️⃣ Add Route Node  
**URL:** `/`

Used to **create or update** a route node.

### **Fields**
- **Route Name**
- **Position**
- **Airport Code**
- **Duration to Next**

### **Behaviors**
- Creates a new route automatically if it does not exist.
- Updates an existing `RouteNode` if a node with that position already exists in the route.

---

## 2️⃣ Nth Node Search  
**URL:** `/nth-search/`

Finds the **Nth node** to the **left** or **right** from a given airport.

### **Example Queries**
- **2 left from C → A**
- **1 right from C → D**

### **Fields**
- **Route Name**
- **Airport Code**
- **N**
- **Direction** (`left` or `right`)

---

## 3️⃣ Shortest Path  
**URL:** `/shortest-path/`

Computes the **shortest duration path** between two airports in a route.

## 4️⃣ Longest Path  
**URL:** `/longest-path/`

Computes the **longest duration path** between two airports in the provided route.

