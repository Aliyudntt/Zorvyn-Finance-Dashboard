from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import (
    UserViewSet,
    TransactionViewSet,
    login,
    SummaryView,
    MonthlyView,
    RecentView
)

router = DefaultRouter()
router.register('users', UserViewSet)
router.register('transactions', TransactionViewSet)

urlpatterns = [
    path('', include(router.urls)),

    # Auth
    path('auth/login/', login),

    # Analytics
    path('analytics/summary/', SummaryView.as_view()),
    path('analytics/monthly/', MonthlyView.as_view()),
    path('analytics/recent/', RecentView.as_view()),
]