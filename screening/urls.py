from django.urls import path
from . import views

app_name = 'screening'

urlpatterns = [
    path('', views.lander, name='lander'),
    path('assessment/', views.screening_questionnaire, name='questionnaire'),
]
