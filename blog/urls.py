from django.urls import path
from . import views


urlpatterns = [
    
    path('api-post-list/' , views.ListApiPost.as_view() , name = 'post-list'),
    path('api-post-create/' , views.CreateApiPost.as_view() , name ='post-create'),

    path('api-post-update-detail/' , views.UpdateAPIView.as_view() , name ='post-update-detail'),
    # path('api-post-delete/' , views.DeleteApiPost.as_view() , name ='post-update-detail'),


    path('api-comment-list-create/' , views.CommentApiListCreate.as_view() , name ='comment-list'),

    # path('api-delete/<str:slug>/' , views.DeleteApiPost.as_view() , name ='delete'),
    path('api-comment-update/<str:slug>/' , views.CommentApiUpdate.as_view() , name ='update'),



    
    
    
    path('home/' , views.ListPost.as_view() , name = 'home'),
    path('create/' , views.CreatePost.as_view() , name ='new'),
    path('update/<str:slug>/' , views.UpdatePost.as_view() , name ='update'),
    path('detail/<str:slug>/' , views.DetailPost.as_view() , name ='detail'),
    path('delete/<str:slug>/' , views.DeletePost.as_view() , name ='delete'),




]
