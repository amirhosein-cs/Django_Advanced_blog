from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import viewsets
from rest_framework.filters import SearchFilter, OrderingFilter
from rest_framework.permissions import IsAuthenticatedOrReadOnly

from .paginations import CustomPagination
from .permissions import IsOwnerOrReadOnly
from .serializers import PostSerializer, CategorySerializer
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
'''


class PostModelViewSet(viewsets.ModelViewSet):
    """
    Provides CRUD operations for published posts.

    Supports filtering by category, status, and author,
    searching by title and content, ordering results,
    and paginating the response.
    """
    permission_classes = [IsAuthenticatedOrReadOnly, IsOwnerOrReadOnly]
    serializer_class = PostSerializer
    queryset = Post.objects.filter(status=1)

    # Enable filtering by specific model fields.
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    # Define fields available for exact filtering.
    filterset_fields = ['category', 'status', 'author']
    # Define fields available for text-based searching.
    search_fields = ['title', 'content']
    # Define fields available for ordering the results.
    ordering_fields = ['author', 'category']
    # Apply custom pagination to limit the number of results per page.
    pagination_class = CustomPagination


class CategoryModelViewSet(viewsets.ModelViewSet):
    """
    Provides CRUD operations for blog categories.
    """


    permission_classes = [IsAuthenticatedOrReadOnly]
    serializer_class = CategorySerializer
    queryset = Category.objects.all()