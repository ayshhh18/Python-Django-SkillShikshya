from rest_framework.pagination import CursorPagination, LimitOffsetPagination, PageNumberPagination


class CustomCursorPagination(CursorPagination):
    page_size = 1
    ordering = "pk"


class CustomPagination(PageNumberPagination):
    page_size = 10
    page_size_query_param = "page_size"
    max_page_size = 100


class PatientPagination(LimitOffsetPagination):
    default_limit = 10
    max_limit = 100


class BookLimitPagination(LimitOffsetPagination):
    default_limit = 10
    max_limit = 100
