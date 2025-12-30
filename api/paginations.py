from rest_framework.pagination import PageNumberPagination
from rest_framework.response import Response





class customPagination(PageNumberPagination):
    page_size_query_param = 'page_size'
    page_query_param = 'page-num'
    max_page_size = 1

def get_paginated_response(self, data):
        return Response({
            'links': {
                'next': self.get_next_link(),
                'previous': self.get_previous_link()
            },
            'total_items': self.page.paginator.count,
            'total_size': self.page_size,
            'results': data
        })
    