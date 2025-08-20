from django.urls import path
from . import views  # Import views from test_app

urlpatterns = [
    path('', views.home, name='home'),
    path('signup/', views.student_signup, name='signup'),
    path('login/', views.student_login, name='login'),
    path('logout/', views.student_logout, name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('take-test/', views.take_test, name='take_test'), 
    path('view-results/', views.view_results, name='view_results'),
    path('update-profile/', views.update_profile, name='update_profile'),
    path('get-topics/<int:subject_id>/', views.get_topics, name='get_topics'),
    path("test-page/<int:test_id>/", views.test_page, name="test_page"),
    path("submit-test/<int:test_id>/", views.submit_test, name="submit_test"), 
]
