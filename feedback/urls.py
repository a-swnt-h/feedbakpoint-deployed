from django.urls import path
from .views import review,add_feedback,edit_feedback,delete_feedback,register,user_login,user_logout,feedback_detail,about

urlpatterns = [
    path('',about,name='about'),
    path('home/',review,name='review'),
    path('register/',register,name='register'),
    path('login/',user_login,name='login'),   
    path('logout/',user_logout,name='logout'),
    path('add/',add_feedback,name='add_feedback'),
    path('edit/<int:id>/',edit_feedback,name='edit_feedback'),
    path('delete/<int:id>/',delete_feedback,name='delete_feedback'),
    path('detail/<int:id>/', feedback_detail, name='feedback_detail'),
]