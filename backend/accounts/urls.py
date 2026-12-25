
from django.urls import path
from .views import CompanySignupView, InviteUserView

urlpatterns = [
    path('signup/', CompanySignupView.as_view(), name='company-signup'),
    path('invite/', InviteUserView.as_view(), name='invite-user'),
]


