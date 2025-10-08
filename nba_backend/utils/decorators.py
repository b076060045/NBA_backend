from nba_backend.utils.responses import NbaBackendException, NbaBackendResponse
from rest_framework import status

def try_catch_decorator(func):
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except NbaBackendException as e:
            print('a')
            print('A:', e.__class__, e.__class__.__module__)
            return e.to_json_response()
        except Exception as e:
            print('b')
            print('B:', e.__class__, e.__class__.__module__)
            print('C:', isinstance(e, NbaBackendException))
            return NbaBackendException(
                error=NbaBackendResponse.INVALID_PARAMETER,
                message=repr(e),
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                data = None
            ).to_json_response()
    return wrapper