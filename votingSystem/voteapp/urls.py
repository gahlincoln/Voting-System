from . import views
from django.urls import path


urlpatterns = [
    path('', views.index, name='index'),
    path('details/<slug:slug>/', views.details, name='details'),
    path('results/<slug:slug>/', views.results, name='results'),
    path('signin/', views.signin, name='signin'),
    path('signup/', views.signup, name='signup'),
    path('signout/', views.signout, name='signout'),
]
