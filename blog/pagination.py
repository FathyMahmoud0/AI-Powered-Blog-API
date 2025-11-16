from rest_framework.pagination import PageNumberPagination
from rest_framework.pagination import LimitOffsetPagination

class PostPagination(PageNumberPagination):
    page_size = 2
    max_page_size = 3
    
class PostPaginationLimit(LimitOffsetPagination):
    default_limit = 1
    max_limit = 2 
    
    
