from rest_framework.pagination import PageNumberPagination


class PagePagination(PageNumberPagination):
    page_size = 10                        # default when none is sent
    page_size_query_param = 'page_size'   # the URL param name
    max_page_size = 100                   # caps ?page_size=100000
