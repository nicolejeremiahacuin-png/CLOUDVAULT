from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib.auth.views import LoginView, LogoutView
from .models import VaultFile
from .forms import VaultFileForm, CustomUserCreationForm

# --- AUTHENTICATION VIEWS ---
class UserLoginView(LoginView):
    template_name = 'registration/login.html'
    redirect_authenticated_user = True

class UserLogoutView(LogoutView):
    next_page = reverse_lazy('login')

class UserRegisterView(CreateView):
    form_class = CustomUserCreationForm
    template_name = 'registration/register.html'
    success_url = reverse_lazy('login')


# --- CORE CRUD CLASS-BASED VIEWS ---

# 1. READ ALL (Dashboard Gallery) - Standard authenticated users can see files
class VaultDashboardView(LoginRequiredMixin, ListView):
    model = VaultFile
    template_name = 'filemanager/dashboard.html'
    context_object_name = 'files'

    def get_queryset(self):
        # Users only see files they uploaded themselves
        return VaultFile.objects.filter(user=self.request.user)


# 2. READ SINGLE (File Details)
class VaultDetailView(LoginRequiredMixin, UserPassesTestMixin, DetailView):
    model = VaultFile
    template_name = 'filemanager/file_detail.html'
    context_object_name = 'file'

    def test_func(self):
        file = self.get_object()
        return self.request.user == file.user or self.request.user.is_staff


# 3. CREATE (Upload File)
class VaultCreateView(LoginRequiredMixin, CreateView):
    model = VaultFile
    form_class = VaultFileForm
    template_name = 'filemanager/add_file.html'
    success_url = reverse_lazy('dashboard')

    def form_valid(self, form):
        # Automatically assign the uploaded file to the logged-in user
        form.instance.user = self.request.user
        return super().form_valid(form)


# 4. UPDATE (Edit Title/Document)
class VaultUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = VaultFile
    form_class = VaultFileForm
    template_name = 'filemanager/edit_file.html'
    success_url = reverse_lazy('dashboard')

    def test_func(self):
        file = self.get_object()
        return self.request.user == file.user or self.request.user.is_staff


# 5. DELETE (Remove File) - Restricted to the owner or Album Admin
class VaultDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = VaultFile
    template_name = 'filemanager/file_confirm_delete.html'
    success_url = reverse_lazy('dashboard')

    def test_func(self):
        file = self.get_object()
        # RBAC: Only the file owner or an explicit staff admin can delete assets
        return self.request.user == file.user or self.request.user.is_staff