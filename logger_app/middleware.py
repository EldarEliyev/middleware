import time
from .models import RequestLog

class APILoggerMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        start_time = time.time()

        response = self.get_response(request)

        duration = time.time() - start_time

        if request.path.startswith('/api/'):
            RequestLog.objects.create(
                endpoint=request.path,
                method=request.method,
                response_code=response.status_code,
                duration=duration
            )

        return response