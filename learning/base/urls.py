from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import AuthorViewSet, GenreViewSet, MyAuthorList

router = DefaultRouter()
router.register('authors', AuthorViewSet)
router.register('genres', GenreViewSet)

urlpatterns = [
    path('my-authors/', MyAuthorList.as_view(), name='my-author-list'),
    path('', include(router.urls)),
]
