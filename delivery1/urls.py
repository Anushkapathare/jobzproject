from django.urls import path
# pyrefly: ignore[missing-import]


from delivery1 import views

urlpatterns = [
  
    path('', views.signin, name='signin'),
]