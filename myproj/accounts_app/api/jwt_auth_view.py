import jwt
from uuid import uuid4
from datetime import timedelta
from jwt.exceptions import PyJWTError
from django.contrib.auth import authenticate
from django.utils import timezone
from rest_framework import HTTP_HEADER_ENCODING
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.exceptions import AuthenticationFailed

key = "secret"


class MyJWTTokenAuthAPI(APIView):
    """
    Require a valid JWT to make a GET request
    """
    def get(self, request):
        # extract the claims from the token
        claims = self.authenticate(request)

        # If the token is ill-formatted.
        if not claims:
            msg = 'Invalid token.'
            raise AuthenticationFailed(msg)

        print(claims)

        return Response(f"{claims['username']} is using my JWT Token Authentication.")

    def authenticate(self, request):
        """
        Returns a payload which is composed of different claims, if a valid token have been provided
        using JWT Token authentication.  Otherwise returns `None`.
        """

        # Get the information from the Authorization header (e.g., "Bearer access.token.123")
        auth = request.META.get('HTTP_AUTHORIZATION', b'')

        if isinstance(auth, str):
            # Work around django test client oddness
            auth = auth.encode(HTTP_HEADER_ENCODING)

        # Split the string to get: ["Bearer", "access.token.123"]
        auth = auth.split()

        # Check if the user asked for Token Authorization
        if not auth or auth[0].lower() != b'bearer':
            return None

        # Check if the header is formatted correctly
        if len(auth) == 1:
            msg = 'Invalid basic header. No credentials provided.'
            raise AuthenticationFailed(msg)
        elif len(auth) > 2:
            msg = 'Invalid basic header. Credentials string should not contain spaces.'
            raise AuthenticationFailed(msg)

        # Decode the header to get the username and the password
        try:
            payload = jwt.decode(auth[1], key, algorithms='HS256')
        except (PyJWTError):
            msg = 'Invalid token.'
            raise AuthenticationFailed(msg)

        return payload


class MyJWTGetTokenAPI(APIView):
    """
    Return access token against username/password.
    """
    def post(self, request):
        user = self.authenticate(request)
        expiry_time = timezone.now() + timedelta(minutes=5)
        payload = {
            "username": user.username,
            "jti": uuid4().hex,     # JWT identifier is a unique string
            "exp": expiry_time   # datetime to epoch
        }
        encoded = jwt.encode(payload, key, algorithm='HS256')
        return Response({"access_token": encoded})

    def authenticate(self, request):
        """
        Returns a `User` object if a correct username and password have been supplied
        via JSON; otherwise, returns `None`.
        """
        userid = request.data.get("username", "")
        password = request.data.get("password", "")

        user = authenticate(username=userid, password=password)

        if user is None:
            raise AuthenticationFailed('Invalid username/password.')

        if not user.is_active:
            raise AuthenticationFailed('User inactive or deleted.')

        return user