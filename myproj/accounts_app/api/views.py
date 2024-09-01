from rest_framework.response import Response
from rest_framework import status
from rest_framework.views import APIView

from accounts_app.api.serializers import RegisterSerializer, UserSerializer


class UserRegistration(APIView):
    '''
    Create a new user based on user data provided via JSON payload
    '''

    def get_response_data(self, user):
        return UserSerializer(user).data

    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        user = serializer.save(request)

        return Response(
            self.get_response_data(user),
            status=status.HTTP_201_CREATED,
        )
