from rest_framework import serializers

class ThreadInfoSerializer(serializers.Serializer):
    thread_id = serializers.IntegerField()
    thread_name = serializers.CharField()
    is_alive = serializers.BooleanField()
    is_daemon = serializers.BooleanField()
    native_id = serializers.IntegerField(required=False)
    message = serializers.CharField()
