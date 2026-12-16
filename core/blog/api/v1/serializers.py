from rest_framework import serializers

from ...models import Post, Category


# class PostSerializer(serializers.Serializer):
#     id = serializers.IntegerField()
#     title = serializers.CharField()


class CategorySerializer(serializers.ModelSerializer):
    """
    Serializes category objects and their fields.
    """
    class Meta:
        model = Category
        fields = ['id', 'name']


class PostSerializer(serializers.ModelSerializer):
    """
    Serializes post objects and handles post creation.

    Provides additional fields for post snippets and URLs.
    Customizes the serialized output depending on the request type.
    """

    # Get the first five characters of the post content.
    snippet = serializers.ReadOnlyField(source='get_snippet')
    # Provide the relative URL of the current post.
    relative_url = serializers.URLField(source='get_relative_url', read_only=True)
    # Generate the absolute URL using a custom method.
    absolute_url = serializers.SerializerMethodField(method_name="get_abs_url")

    # category = serializers.SlugRelatedField(many=False,read_only=True ,slug_field='name')
    class Meta:
        model = Post
        fields = ['id', 'author', 'title', 'image', 'content', 'category', 'status', 'snippet', 'relative_url',
                  'absolute_url', 'published_date']
        # Prevent clients from assigning an author manually.
        read_only_fields = ['author']

    def get_abs_url(self, obj):
        """
        Returns the absolute URL of the current post.
        """
        request = self.context.get("request")
        return request.build_absolute_uri(obj.pk)

    def to_representation(self, instance):
        """
        Customizes the serialized representation of a post.

        Removes unnecessary fields depending on whether
        the request is for a list or a single post.
        """


        request = self.context.get("request")
        rep = super().to_representation(instance)


        # Customize the response for a single post.
        if request.parser_context.get('kwargs'):

            rep['state'] = 'single'
            rep.pop('snippet')
            rep.pop('relative_url')
            rep.pop('absolute_url')
        # Customize the response for a list of posts.
        else:

            rep['state'] = 'list'
            rep.pop('content')

        # Replace the category ID with its serialized representation.
        rep['category'] = CategorySerializer(instance.category).data
        return rep

    def create(self, validated_data):
        """
        Assigns the authenticated user as the author
        before creating a new post.
        """
        validated_data['author'] = self.context.get('request').user
        return super().create(validated_data)
