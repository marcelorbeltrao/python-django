from rest_framework.decorators import api_view
from rest_framework.response import Response
from datetime import datetime

@api_view(['GET'])
def index(request):
    return Response({'message': 'API is running!'})

@api_view(['GET'])
def health(request):
    return Response({
        'status': 'OK',
        'timestamp': datetime.utcnow().isoformat()
    })
