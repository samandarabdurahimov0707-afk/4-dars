from django.urls import path

from .views import (home, new_detail, new_by_category, add_new, update_new,
                    delete_new, save_comment, update_comment, delete_comment,
                    add_like_for_new)


urlpatterns = [
    path('', home, name='home'),
    path('news/<int:new_id>/', new_detail, name='detail'),
    path('news/<int:new_id>/update/', update_new, name='update_new'),
    path('news/<int:new_id>/delete/', delete_new, name='delete_new'),
    path('news/add/', add_new, name='add_new'),

    path('news/add/<int:new_id>/like/', add_like_for_new, name='add_like_for_new'),

    path('news/<int:new_id>/comment/add/', save_comment, name='save_comment'),
    path('news/<int:new_id>/comment/<int:comment_id>/update/', update_comment, name='update_comment'),
    path('news/comment/<int:comment_id>/delete/', delete_comment, name='delete_comment'),

    path('categories/<int:category_id>/', new_by_category, name='new_by_category'),
]