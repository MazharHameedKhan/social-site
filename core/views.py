# core/views.py
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.models import User
from .forms import RegisterForm, PostForm, CommentForm, ProfileForm
from .models import Post, Comment, Like, FriendRequest, Profile

def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            try:
                user = form.save()
                Profile.objects.create(user=user)
                login(request, user)
                return redirect('home')
            except Exception as e:
                print(f"Error creating Profile: {e}")
                form.add_error(None, f"Error creating profile: {e}")
        else:
            print(f"Form errors: {form.errors}")
    else:
        form = RegisterForm()
    pending_requests = FriendRequest.objects.filter(to_user=request.user, accepted=False) if request.user.is_authenticated else []
    return render(request, 'core/register.html', {'form': form, 'pending_requests': pending_requests})

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('home')
    else:
        form = AuthenticationForm()
    pending_requests = FriendRequest.objects.filter(to_user=request.user, accepted=False) if request.user.is_authenticated else []
    return render(request, 'core/login.html', {'form': form, 'pending_requests': pending_requests})

@login_required
def home(request):
    posts = Post.objects.all().order_by('-created_at')
    post_form = PostForm()
    comment_form = CommentForm()
    if request.method == 'POST' and request.user.is_authenticated:
        post_form = PostForm(request.POST, request.FILES)
        if post_form.is_valid():
            post = post_form.save(commit=False)
            post.author = request.user
            post.save()
            return redirect('home')
    pending_requests = FriendRequest.objects.filter(to_user=request.user, accepted=False) if request.user.is_authenticated else []
    return render(request, 'core/home.html', {
        'posts': posts,
        'post_form': post_form if request.user.is_authenticated else None,
        'comment_form': comment_form if request.user.is_authenticated else None,
        'pending_requests': pending_requests
    })

@login_required
def update_post(request, post_id):
    post = get_object_or_404(Post, id=post_id, author=request.user)
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES, instance=post)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = PostForm(instance=post)
    pending_requests = FriendRequest.objects.filter(to_user=request.user, accepted=False)
    return render(request, 'core/update_post.html', {'form': form, 'pending_requests': pending_requests})

@login_required
def delete_post(request, post_id):
    post = get_object_or_404(Post, id=post_id, author=request.user)
    if request.method == 'POST':
        post.delete()
        return redirect('home')
    pending_requests = FriendRequest.objects.filter(to_user=request.user, accepted=False)
    return render(request, 'core/delete_confirm.html', {'object': post, 'pending_requests': pending_requests})

@login_required
def comment_post(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.author = request.user
            comment.post = post
            comment.save()
            return redirect('home')
    return redirect('home')

@login_required
def like_post(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    like, created = Like.objects.get_or_create(post=post, user=request.user)
    if not created:
        like.delete()
    return redirect('home')

# core/views.py (profile view)
@login_required
def profile(request, username=None):
    if username:
        user = get_object_or_404(User, username=username)
    else:
        user = request.user
    profile, created = Profile.objects.get_or_create(user=user)
    posts = Post.objects.filter(author=user).order_by('-created_at')
    if request.method == 'POST' and user == request.user:
        form = ProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            return redirect('profile', username=user.username)
        else:
            print(f"ProfileForm errors: {form.errors}")
    else:
        form = ProfileForm(instance=profile)
    
    # Friend request logic for template
    context = {
        'profile': profile,
        'posts': posts,
        'form': form if user == request.user else None,
        'pending_requests': FriendRequest.objects.filter(to_user=request.user, accepted=False),
        'is_friend_request_sent': request.user.sent_requests.filter(to_user=profile.user, accepted=False).exists() if user != request.user else False,
        'is_friend_request_received': request.user.received_requests.filter(from_user=profile.user, accepted=False).exists() if user != request.user else False,
        'is_friend': (request.user.sent_requests.filter(to_user=profile.user, accepted=True).exists() or 
                      request.user.received_requests.filter(from_user=profile.user, accepted=True).exists()) if user != request.user else False,
    }
    if context['is_friend_request_received']:
        context['received_request_id'] = request.user.received_requests.get(from_user=profile.user).id
    return render(request, 'core/profile.html', context)

@login_required
def send_friend_request(request, user_id):
    to_user = get_object_or_404(User, id=user_id)
    FriendRequest.objects.get_or_create(from_user=request.user, to_user=to_user)
    return redirect('profile', username=to_user.username)

@login_required
def accept_friend_request(request, request_id):
    fr = get_object_or_404(FriendRequest, id=request_id, to_user=request.user)
    fr.accepted = True
    fr.save()
    return redirect('profile')

@login_required
def decline_friend_request(request, request_id):
    fr = get_object_or_404(FriendRequest, id=request_id, to_user=request.user)
    fr.delete()
    return redirect('profile')

@login_required
def unfriend(request, user_id):
    friend = get_object_or_404(User, id=user_id)
    FriendRequest.objects.filter(from_user=request.user, to_user=friend, accepted=True).delete()
    FriendRequest.objects.filter(from_user=friend, to_user=request.user, accepted=True).delete()
    return redirect('profile', username=friend.username)