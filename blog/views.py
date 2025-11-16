from django.shortcuts import render
from.models import Post,Comment
# Create your views here.
from django.views.generic import UpdateView,DetailView,DeleteView,ListView,CreateView
from .forms import Create
from django.urls import reverse_lazy
from .serializer import PostSerializer,CreateSerializer , CommentSerializer ,UpdateCommentSerializer
from .pagination import PostPagination,PostPaginationLimit

from rest_framework.pagination import PageNumberPagination
from rest_framework import filters
from rest_framework import generics

from rest_framework.permissions import AllowAny ,IsAuthenticated ,IsAuthenticatedOrReadOnly ,IsAdminUser
from .permission import CustomAccessPermission

class ListApiPost(generics.ListCreateAPIView):
    queryset = Post.objects.all()
    serializer_class = PostSerializer
    permission_classes = [CustomAccessPermission]
    filter_backends = [filters.SearchFilter ,filters.OrderingFilter]
    search_fields  = ['title', 'content']
    ordering_fields = ['author','created_at']
    pagination_class = PageNumberPagination
    
class CreateApiPost(generics.CreateAPIView):
    serializer_class = CreateSerializer
    permission_classes = [AllowAny]
    
class UpdateAPIView(generics.RetrieveUpdateAPIView):
    queryset = Post.objects.all()
    serializer_class = PostSerializer
    permission_classes = [AllowAny] 

    def get_queryset(self):
        return Post.objects.filter(author=self.request.user)

    
class DeleteApiPost(generics.DestroyAPIView):
    serializer_class = PostSerializer
    queryset = Post.objects.all()
    permission_classes = [AllowAny] 
    
    
class CommentApiListCreate(generics.ListCreateAPIView):
    serializer_class = CommentSerializer
    queryset = Comment.objects.all()
    permission_classes = [AllowAny]
    pagination_class = PageNumberPagination
    filter_backends = [filters.SearchFilter ,filters.OrderingFilter]
    
class CommentApiUpdate(generics.UpdateAPIView):
    serializer_class = UpdateCommentSerializer
    queryset = Comment.objects.all()
    lookup_field = 'slug'
    
    
    
    def perform_update(self, serializer):
        comment = self.get_object()
        if comment.user != self.request.user:
            raise PermissionDenied("You can only edit your own comments.")
        serializer.save()
    
class ListPost(ListView):
    model = Post
    template_name = 'post/home.html'
    queryset = Post.objects.all()
    context_object_name = 'posts'

    
class CreatePost(CreateView):
    template_name = 'post/create.html'
    fields = ['title', 'author', 'content']
    model = Post
    context_object_name = 'form'
    success_url = reverse_lazy('home')
    
class UpdatePost(UpdateView):
    model = Post
    template_name = 'post/update.html'
    fields = ['title', 'author', 'content']
    slug_field = 'slug'
    slug_url_kwarg = 'slug'
    success_url = reverse_lazy('home')

class DetailPost(DetailView):
    model = Post
    template_name = 'post/detail.html'
    slug_field = 'slug'
    slug_url_kwarg = 'slug'
    context_object_name = 'post'
    
class DeletePost(DeleteView):
    model = Post
    template_name = 'post/delete.html'
    slug_field = 'slug'
    slug_url_kwarg = 'slug'
    context_object_name = 'post'
    success_url = reverse_lazy('home')