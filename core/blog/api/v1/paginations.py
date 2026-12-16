from rest_framework import pagination
from rest_framework.response import Response

class CustomPagination(pagination.PageNumberPagination):
    """
    Custom page-number pagination for API responses.

    Limits each page to three objects and provides
    pagination links and additional metadata.
    """
    page_size = 3
    def get_paginated_response(self, data):
        """
        Returns a customized paginated response.

        Includes next and previous links, total object count,
        total number of pages, and the current page results.
        """
        return Response({
            'links': {
                'next': self.get_next_link(),
                'previous': self.get_previous_link()
            },
            'total_objects': self.page.paginator.count,
            'total_pages': self.page.paginator.num_pages,
            'results': data
        })