from rest_framework import status, viewsets
from rest_framework.permissions import IsAuthenticatedOrReadOnly,IsAdminUser
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.generics import ListAPIView,ListCreateAPIView,RetrieveUpdateDestroyAPIView
from rest_framework import mixins,viewsets
from .serializers import PostSerializer,CategorySerializer
from django.shortcuts import get_object_or_404
from ...models import Post, Category

"""
@api_view(["GET","POST"])
@permission_classes([IsAuthenticatedOrReadOnly])
def postlist(request):
    if request.method == "GET":
        posts = Post.objects.filter(status=1)
        serializer = PostSerializer(posts,many=True)
        return Response(serializer.data)
    elif request.method == "POST":
        serializer = PostSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)
&&


@api_view(["GET","PUT","DELETE"])
def postdetail(request,id):
    post = get_object_or_404(Post,pk=id,status=1)
    if request.method == "GET":
        serializer = PostSerializer(post)
        return Response(serializer.data)
    elif request.method == "PUT":
        serializer = PostSerializer(post,data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)
    elif request.method == "DELETE":
        post.delete()
        return Response({"detail":"the post removed" },status=status.HTTP_204_NO_CONTENT)
"""


'''
class PostList(APIView):
    """This class treats the getting of the posts and create new posts"""

    permission_classes = [IsAuthenticatedOrReadOnly,IsAdminUser]
    serializer_class = PostSerializer

    def get(self,request):
        """ retries a list of all posts """
        posts = Post.objects.filter(status=1)
        serializer = PostSerializer(posts,many=True)
        return Response(serializer.data)
    def post(self,request):
        """create a post with the provided data"""
        serializer = PostSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)
'''




'''
class PostDetail(APIView):
    """getting a posts for updating the posts"""
    permission_classes = [IsAuthenticatedOrReadOnly,IsAdminUser]
    serializer_class = PostSerializer

    def get(self,request,id):
        """ retrieves a single post """
        post = get_object_or_404(Post,pk=id,status=1)
        serializer = PostSerializer(post)
        return Response(serializer.data)
    def put(self,request,id):
        """ update a post """
        post = get_object_or_404(Post,pk=id,status=1)
        serializer = PostSerializer(post,data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)
    def delete(self,request,id):
        """ delete a single post """
        post = get_object_or_404(Post,pk=id,status=1)
        post.delete()
        return Response({"detail":"the post removed" },status=status.HTTP_204_NO_CONTENT)
'''
class PostList(ListCreateAPIView):
    """This class treats the getting of the posts and create new posts"""
    permission_classes = [IsAuthenticatedOrReadOnly,IsAdminUser]
    serializer_class = PostSerializer
    queryset = Post.objects.filter(status=1)

class PostDetail(RetrieveUpdateDestroyAPIView):
    """getting a posts for updating the posts"""
    permission_classes = [IsAuthenticatedOrReadOnly,IsAdminUser]
    serializer_class = PostSerializer
    queryset = Post.objects.filter(status=1)

class PostModelViewSet(viewsets.ModelViewSet):
    """this class for test and see Viewsets"""
    permission_classes = [IsAuthenticatedOrReadOnly]
    serializer_class = PostSerializer
    queryset = Post.objects.filter(status=1)

class CategoryModelViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticatedOrReadOnly]
    serializer_class = CategorySerializer
    queryset = Category.objects.all()