from django.urls import path, include
from . import views
from rest_framework import routers

app_name = "api-v1"
router = routers.DefaultRouter()
router.register('post', views.PostModelViewSet,basename='Post')
router.register('category', views.CategoryModelViewSet,basename='Category')

urlpatterns = router.urls


# urlpatterns = [
#     # path("post/", views.PostList.as_view(), name="post-list"),
#     # path("post/<int:pk>/",views.PostDetail.as_view(),name="post-detail"),
#     # path("post/", views.PostViewSet.as_view({'get':'list','post':'create'}), name="post-list"),
#     # path("post/<int:pk>/", views.PostViewSet.as_view({'get':'retrieve','put':'update','patch':'partial_update','delete':'destroy'}), name="post-detail"),
# ]