from django.urls import path
from blogs.views import *

urlpatterns = [
    path('', home_page, name='home_page'),
    path('blog-list/', blog_list_page, name='blog_list_page'),
    path('del-blog/<str:c_id>', delete_blog, name='delete_blog'),
    path('edit-blog/<str:c_id>', edit_blog, name='edit_blog'),
    path('add-blog/', add_blog, name='add_blog'),
]
