from rest_framework.response import Response
from rest_framework import status


class NbaBackendResponse:
    """
    A utility class for consistent API responses.
    All methods return a DRF Response object with a standardized format.
    """
    INVALID_PARAMETER = 'Invalid parameter'
    INTERNAL_SERVER_ERROR = 'Internal server error'
    
    @staticmethod
    def _create_response(data=None, message='', status_code=status.HTTP_200_OK, status_type='success'):
        """
        Create a standardized response object.
        """
        if data is None:
            data = {}
            
        return Response(
            data={
                'status': status_type,
                'data': data,
                'message': message
            },
            status=status_code
        )
    
    @classmethod
    def success(cls, data=None, message='Success'):
        """
        Return a successful response (200 OK).
        """
        return cls._create_response(data=data, message=message, status_code=status.HTTP_200_OK)
    
    @classmethod
    def error(cls, error, message='Error', status_code=status.HTTP_400_BAD_REQUEST, data=None):
        """
        Return an error response with the specified status code.
        """
        return cls._create_response(
            data=data,
            message=f"[{error}]" + ' ' + message,
            status_code=status_code,
            status_type='error'
        )

class NbaBackendException(Exception):
    def __init__(self, error, data, message, status_code=status.HTTP_400_BAD_REQUEST):
        self.error = error
        self.data = data
        self.message = message
        self.status_code = status_code

    def to_json_response(self):
        return NbaBackendResponse.error(
            error = self.error,
            message=self.message,
            status_code=self.status_code,
            data=self.data
        )
            

