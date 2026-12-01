from django.urls import path
from . import views


app_name = 'account'

urlpatterns = [
    path('profile/<int:pk>/',views.ProfileView.as_view(),name='profile'),
    # path('profile/',views.profile,name='profile'),
    path('register/',views.Registration.as_view(),name='register'),
    path('login/',views.Signin.as_view(),name="login"),
    path('logout/',views.Signout.as_view(),name='logout'),
    path('update/',views.Update.as_view(),name='edit_profile'),
    path('myposts/<int:pk>',views.MyPost.as_view(),name='my_post')
]