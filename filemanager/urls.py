from django.urls import path
from . import views

urlpatterns = [
    # Auth
    path('login/', views.UserLoginView.as_view(), name='login'),
    path('logout/', views.UserLogoutView.as_view(), name='logout'),
    path('signup/', views.UserRegisterView.as_view(), name='signup'),
    
    # Vault Assets CRUD
    path('', views.VaultDashboardView.as_view(), name='dashboard'),
    path('file/<int:pk>/', views.VaultDetailView.as_view(), name='file_detail'),
    path('upload/', views.VaultCreateView.as_view(), name='add_file'),
    path('file/<int:pk>/edit/', views.VaultUpdateView.as_view(), name='edit_file'),
    path('file/<int:pk>/delete/', views.VaultDeleteView.as_view(), name='delete_file'),
]