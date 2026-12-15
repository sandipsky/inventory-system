from django.db.models import ProtectedError
from rest_framework.response import Response
from rest_framework.views import exception_handler as drf_exception_handler


def exception_handler(exc, context):
    """
    DRF's handler, plus 409 for deleting a record that others still point to
    (a ForeignKey with on_delete=PROTECT), which DRF would answer with 500.
    """
    if isinstance(exc, ProtectedError):
        return Response(
            {'detail': 'This record is still used by other records, so it cannot be deleted'},
            status=409,
        )
    return drf_exception_handler(exc, context)
