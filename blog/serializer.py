from rest_framework import serializers 
from .models import Post ,Comment

class PostSerializer(serializers.ModelSerializer):
    
    detail = serializers.HyperlinkedIdentityField(
        
            view_name = 'detail',
            lookup_field = 'slug'
        )
    delete = serializers.HyperlinkedIdentityField(
        
            view_name = 'delete',
            lookup_field = 'slug'
        )
    update = serializers.HyperlinkedIdentityField(
        
            view_name = 'update',
            lookup_field = 'slug'
        )
    
    user = serializers.SerializerMethodField()
    
    class Meta:
        model = Post
        fields = ['detail','delete','update','title' ,'content' ,'author' , 'created_at' , 'user' ]
    
    def get_user(self,obj):
        return obj.author.username
class UpdateSerializer(serializers.ModelSerializer):
    
    
    user = serializers.SerializerMethodField()
    
    class Meta:
        model = Post
        fields = ['title' ,'content' ,'author' , 'created_at' , 'user']
    
    def get_user(self,obj):
        return obj.author.username
        
    def get_queryset(self):
        # Only allow user to update their own posts
        return Post.objects.filter(author=self.request.user)

    
    
class CreateSerializer(serializers.ModelSerializer):
    
    
    user = serializers.SerializerMethodField()
    
    class Meta:
        model = Post
        fields = ['title' ,'content' ,'author' , 'created_at' , 'user']
    
    def get_user(self,obj):
        return obj.author.username
    
class CommentSerializer(serializers.ModelSerializer):
    
    user = serializers.SerializerMethodField()
    class Meta:
        model = Comment
        fields = ['user' ,'post' , 'content']
    
    def get_user(self,obj):
        return obj.user.username
class UpdateCommentSerializer(serializers.ModelSerializer):
    
    # slug = serializers.SlugField()
    user = serializers.SerializerMethodField()
    class Meta:
        model = Comment
        fields = ['user' , 'post' , 'content']
    
    def get_user(self,obj):
        return obj.user.username

