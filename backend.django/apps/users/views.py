from datetime import timedelta

from django.utils import timezone
from rest_framework import viewsets
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.tokens import AccessToken

from common.permissions import HasOperation
from .models import User
from .serializers import MeSerializer, UserSerializer

# Five wrong passwords lock the account for an hour, like the Java backend
MAX_ATTEMPTS = 5
LOCK_DURATION = timedelta(hours=1)


def rejected(message):
    return Response({'detail': message}, status=401)


class LoginView(APIView):
    permission_classes = [AllowAny]
    authentication_classes = []

    def post(self, request):
        user = User.objects.filter(username=request.data.get('username')).first()
        if user is None or not user.is_active:
            return rejected('Invalid username or password')

        if user.is_account_locked:
            if user.lock_time and timezone.now() < user.lock_time + LOCK_DURATION:
                return rejected('Account is locked. Try again later.')
            # The lock has expired
            user.is_account_locked = False
            user.failed_attempt = 0

        if not user.check_password(request.data.get('password') or ''):
            user.failed_attempt += 1
            if user.failed_attempt >= MAX_ATTEMPTS:
                user.is_account_locked = True
                user.lock_time = timezone.now()
            user.save()
            return rejected('Invalid username or password')

        user.failed_attempt = 0
        user.lock_time = None
        user.save()
        return Response({'token': str(AccessToken.for_user(user))})


class MeView(APIView):
    # IsAuthenticated comes from the settings default; request.user comes from the token

    def get(self, request):
        return Response(MeSerializer(request.user).data)


class UserViewSet(viewsets.ModelViewSet):
    # select_related: fetch each user's role in the same query
    queryset = User.objects.select_related('role')
    serializer_class = UserSerializer
    permission_classes = [IsAuthenticated, HasOperation]

    operations = {
        'list': 'ViewUser',
        'retrieve': 'ViewUser',
        'create': 'CreateUser',
        'update': 'EditUser',
        'partial_update': 'EditUser',
        'destroy': 'DeleteUser',
    }

    filterset_fields = ['is_active', 'role']
    search_fields = ['username', 'full_name', 'email']
    ordering_fields = ['id', 'username', 'full_name', 'email', 'is_active']

    def destroy(self, request, *args, **kwargs):
        user = self.get_object()
        if user == request.user:
            return Response({'detail': 'You cannot delete your own account.'}, status=409)
        user.delete()
        return Response(status=204)
