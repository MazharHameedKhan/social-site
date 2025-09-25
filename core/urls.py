# core/urls.py
from django.urls import path
from django.contrib.auth.views import LogoutView
from .views import (
    register, login_view, home, update_post, delete_post, comment_post, like_post,
    profile, send_friend_request, accept_friend_request, decline_friend_request, unfriend
)

urlpatterns = [
    path('register/', register, name='register'),
    path('login/', login_view, name='login'),
    path('logout/', LogoutView.as_view(next_page='/'), name='logout'),
    path('', home, name='home'),
    path('post/update/<int:post_id>/', update_post, name='update_post'),
    path('post/delete/<int:post_id>/', delete_post, name='delete_post'),
    path('post/comment/<int:post_id>/', comment_post, name='comment_post'),
    path('post/like/<int:post_id>/', like_post, name='like_post'),
    path('profile/', profile, name='profile'),
    path('profile/<str:username>/', profile, name='profile'),
    path('friend/request/<int:user_id>/', send_friend_request, name='send_friend_request'),
    path('friend/accept/<int:request_id>/', accept_friend_request, name='accept_friend_request'),
    path('friend/decline/<int:request_id>/', decline_friend_request, name='decline_friend_request'),
    path('friend/unfriend/<int:user_id>/', unfriend, name='unfriend'),
]