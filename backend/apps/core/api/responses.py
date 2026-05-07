from rest_framework.response import Response
from rest_framework import status


def success_response(data=None, message="", status_code=status.HTTP_200_OK):
    return Response(
        {"success": True, "data": data, "message": message},
        status=status_code,
    )


def error_response(error, detail=None, status_code=status.HTTP_400_BAD_REQUEST):
    return Response(
        {"success": False, "error": error, "detail": detail or {}},
        status=status_code,
    )


def paginated_response(data, total_count, message=""):
    return Response(
        {"success": True, "data": data, "count": total_count, "message": message},
    )
