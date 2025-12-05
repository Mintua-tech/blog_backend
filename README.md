Senior Backend Developer Assessment: Analytics API

This repository contains the Django REST Framework (DRF) solution for the Senior Backend Developer Assessment, implementing three complex analytics APIs with a focus on efficient Django ORM usage, dynamic filtering, and time-series aggregation.

General Approach

Efficient ORM: All API methods utilize annotate, values, Count, and select_related/prefetch_related to minimize database hits and prevent N+1 queries.

Dynamic Filtering: A custom utility (query_utils.py) parses complex, pipe-separated filter strings (e.g., field__operator=value) into Django Q objects, allowing filtering across related models (e.g., blog__author__country__name__eq=USA).

Time-Series & Comparison: Trunc functions (TruncMonth, TruncWeek, etc.) are used for aggregation, and the performance API implements in-memory comparison logic to calculate growth percentages (z) against the previous period.

Custom Output: The views explicitly structure the results to meet the required x, y, and z keys for all APIs.

Installation Steps

Clone the repository:

git clone <your-repository-url>
cd <repository-name>


Create and activate a virtual environment:

python -m venv venv
source venv/bin/activate  # On Windows, use `venv\Scripts\activate`


Install dependencies:
(Assuming a standard Django/DRF setup)

pip install django djangorestframework psycopg2-binary # or sqlite


Setup Django Project Structure:
(Note: This solution assumes an existing Django project named analytics_project)

# Create the project and app (if not already done)
# django-admin startproject analytics_project .
# python manage.py startapp analytics_app


Place the provided models.py, serializers.py, views.py, urls.py, and query_utils.py into the analytics_app directory.

Configure Settings:
Ensure analytics_app and rest_framework are added to INSTALLED_APPS in analytics_project/settings.py.

Apply Migrations:

python manage.py makemigrations 
python manage.py migrate


Create Sample Data (Optional, but recommended for testing):
You would typically use a custom management command or fixtures to load sample User, Country, Blog, and BlogView data to test the APIs.

Run the Server:

python manage.py runserver


API Endpoints and Example Queries

All endpoints are under the /analytics/ path.

1. API #1 — /analytics/blog-views/

Groups blogs and views by object_type over a range.




Dynamic multi-table filtering.

Example (Group by Country, last month, filtered by specific author):

GET /analytics/blog-views/?object_type=country&range=month&filters=blog__author__username__eq=john_doe


Output Structure: [{ "x": "USA", "y": 50, "z": 1200 }, ...]

2. API #2 — /analytics/top/



Dynamic multi-table filtering.

Example (Top 10 Users, last year, filtering out one user):

GET /analytics/top/?top=user&range=year&filters=blog__author__username__not=admin


Output Structure (user top): [{ "x": "jane_doe", "y": "Canada", "z": 8500 }, ...]

3. API #3 — /analytics/performance/

Shows time-series performance for a user or all users.



Dynamic multi-table filtering.

Example (Monthly performance for user ID 1):

GET /analytics/performance/?compare=month&user_id=1


Output Structure: [{ "x": "2023-11 (+5 Blogs)", "y": 450, "z": "+12.50%" }, ...]

Dynamic Filter Syntax

The filters query parameter uses a pipe (|) to separate filters and an underscore (__) convention to specify the lookup field and operator.

Format: field__operator=value|another_field__operator=value

Operator

Syntax Example

ORM Equivalent

Equals

field__eq=value or field=value

field=value

Not Equals

field__not=value

~Q(field=value) (Exclusion)

In List

field__in=1,2,3

field__in=[1, 2, 3]

Greater Than

field__gt=100

field__gt=100

Contains

field__contains=search

field__contains='search'