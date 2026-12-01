from django.urls import path
from . import views

app_name = 'blog'

urlpatterns = [
    # path('test/', views.test),
    path('', views.PostListView.as_view(),name='posts'),
    path('post/<int:pk>/', views.PostDetail.as_view(),name='post_detail'),
    path('create/', views.CreatePost.as_view(),name='create'),
    path('edit/post/<int:pk>', views.EditPost.as_view(), name='edit_post'),
    path('delete/post/<int:pk>', views.PostDeleteView.as_view(), name='delete_post')
]