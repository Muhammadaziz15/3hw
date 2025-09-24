from django.urls import path
from app.main.views import CategoryLIstView, BookDetailView, BookListView, AuthorCreateView, AuthorDeleteView, AuthorDetailView,AuthorListView, AuthorUpdateView

urlpatterns = [
    path('categories/', CategoryLIstView.as_view(), name='categories'),
    path('categories/<int:pk>/books/', BookListView.as_view(), name='book_list'),
    path('books/<int:pk>/', BookDetailView.as_view(), name='book_list'),
    path('create_author', AuthorCreateView.as_view(), name='author_create'),
    path('delete_author', AuthorDeleteView.as_view(),name='author_delete'),
    path('detail_author', AuthorDetailView.as_view(), name='author_detail'),
    path('listView_author', AuthorListView.as_view(), name='author_ListView'),
    path('Update_authior', AuthorUpdateView.as_view(),name='author_Updateview'),
]
