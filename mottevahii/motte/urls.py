from django.contrib import admin
from django.urls import path
from .views import *

urlpatterns = [
    # path('',table_view ,name="table_view"),
    path("edit/", EntryAPIView.as_view(), name="update_table"),
    path('edit/<int:pk>/', delete_entry),
    path('gs/', MonthlyReportListAPIView.as_view(), name="update_table"),

    
    # path("create/", create_table, name="create"),
    # path('report/', generate_monthly_report, name='monthly_report'),

]
