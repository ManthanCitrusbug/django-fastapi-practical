import threading
import time, logging, datetime

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .serializers import ThreadInfoSerializer

logger = logging.getLogger(__name__)

global thread_id
thread_id = 0

class ThreadInfoView(APIView):
    currenttime = datetime.datetime.now()
    """
    API endpoint that returns information about the current thread.
    
    This endpoint demonstrates thread information and includes a 2-second blocking delay
    to simulate a blocking IO operation. It shows how Django handles concurrent requests
    with its threading model.
    
    ### Example
    ```
    GET /api/threads/thread-info/
    ```
    
    ### Response
    - `thread_id`: Unique identifier for the thread
    - `thread_name`: Human-readable name of the thread
    - `is_alive`: Boolean indicating if the thread is alive
    - `is_daemon`: Boolean indicating if the thread is a daemon thread
    - `native_id`: Native thread ID (if available)
    - `message`: Informational message about the endpoint
    """
    def get(self, request):
        current_thread = threading.current_thread()
        global thread_id
        print(current_thread.ident, "============== 33", thread_id)
        logger.info("First Endpoint started")
        data = {
            'thread_id': current_thread.ident,
            'thread_name': current_thread.name,
            'is_alive': current_thread.is_alive(),
            'is_daemon': current_thread.daemon,
            'native_id': getattr(current_thread, 'native_id', None),
            'message': 'This is the first API endpoint with blocking IO'
        }
        logger.info("Before sleep")
        # Simulate blocking IO
        
        time.sleep(2)
        thread_id += 1
        print("request First Thread ID: ", thread_id, "Current Time: ", self.currenttime)
        logger.info("After sleep")
        # data['thread_id'] = thread_id
        serializer = ThreadInfoSerializer(data=data)
        if serializer.is_valid():
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class AnotherThreadInfoView(APIView):
    currenttime = datetime.datetime.now()
    """
    Second API endpoint that returns information about the current thread.
    
    This endpoint is similar to the first one but includes a longer 5-second blocking delay
    to better demonstrate thread behavior under longer-running operations.
    
    ### Example
    ```
    GET /api/threads/another-thread-info/
    ```
    
    ### Response
    - `thread_id`: Unique identifier for the thread
    - `thread_name`: Human-readable name of the thread
    - `is_alive`: Boolean indicating if the thread is alive
    - `is_daemon`: Boolean indicating if the thread is a daemon thread
    - `native_id`: Native thread ID (if available)
    - `message`: Informational message about the endpoint
    """
    def get(self, request, datetime = datetime.datetime.now()):
        logger.info("Second Endpoint started")
        current_thread = threading.current_thread()
        global thread_id
        print(current_thread.ident, "============== 74", thread_id)
        data = {
            'thread_id': current_thread.ident,
            'thread_name': current_thread.name,
            'is_alive': current_thread.is_alive(),
            'is_daemon': current_thread.daemon,
            'native_id': getattr(current_thread, 'native_id', None),
            'message': 'This is the second API endpoint with longer blocking IO'
        }
        logger.info("Before sleep")
        # global thread_id
        # Simulate a longer blocking IO operation
        time.sleep(5)
        thread_id += 2
        print("Request second Thread ID: ", thread_id, "Current Time: ", datetime)
        logger.info(f"After sleep {thread_id}")
        serializer = ThreadInfoSerializer(data=data)
        if serializer.is_valid():
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
