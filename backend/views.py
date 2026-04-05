from rest_framework.viewsets import ModelViewSet
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from datetime import datetime

from rest_framework.decorators import api_view
from rest_framework.authtoken.models import Token
from django.contrib.auth import authenticate

from .models import User, Transaction
from .serializers import UserSerializer, TransactionSerializer
from .permissions import IsAdmin, IsAnalystOrAdmin
from .services import get_summary, monthly_trends, recent_activity


class UserViewSet(ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [IsAuthenticated, IsAdmin]


class TransactionViewSet(ModelViewSet):
    queryset = Transaction.objects.all()
    serializer_class = TransactionSerializer
    permission_classes = [IsAuthenticated, IsAnalystOrAdmin]

    def get_queryset(self):
        user = self.request.user
        qs = Transaction.objects.filter(is_deleted=False)

        if user.role != 'admin':
            qs = qs.filter(user=user)

        start_date = self.request.query_params.get('start_date')
        end_date = self.request.query_params.get('end_date')

        if start_date and end_date:
            try:
                start = datetime.strptime(start_date, "%Y-%m-%d").date()
                end = datetime.strptime(end_date, "%Y-%m-%d").date()
                qs = qs.filter(date__range=[start, end])
            except ValueError:
                return qs.none()

        return qs

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    def perform_destroy(self, instance):
        instance.is_deleted = True
        instance.save()


class SummaryView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        return Response(get_summary(request.user))


class MonthlyView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        return Response(monthly_trends(request.user))


class RecentView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        return Response(recent_activity(request.user))
    
@api_view(['POST'])
def login(request):
    user = authenticate(
        request,
        username=request.data.get('username'),
        password=request.data.get('password')
    )

    if not user:
        return Response({'error': 'Invalid credentials'}, status=400)

    if not user.is_active:
        return Response({'error': 'Account inactive'}, status=403)

    token, _ = Token.objects.get_or_create(user=user)
    return Response({'token': token.key})    