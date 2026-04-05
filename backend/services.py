
from django.db.models import Sum
from django.db.models.functions import TruncMonth
from .models import Transaction
from django.db.models import Q


def get_summary(user):
    qs = Transaction.objects.filter(user=user, is_deleted=False)

    income = qs.filter(type='income').aggregate(total=Sum('amount'))['total'] or 0
    expense = qs.filter(type='expense').aggregate(total=Sum('amount'))['total'] or 0

    return {
        'total_income': income,
        'total_expense': expense,
        'net_balance': income - expense
    }


def monthly_trends(user):
    qs = Transaction.objects.filter(user=user, is_deleted=False)

    return qs.annotate(month=TruncMonth('date')).values('month').annotate(
        income=Sum('amount', filter=Q(type='income')),
        expense=Sum('amount', filter=Q(type='expense'))
    )
def recent_activity(user):
    return Transaction.objects.filter(user=user).order_by('-created_at')[:5]