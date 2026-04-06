from django.db.models import Sum, Q, F, Value, DecimalField
from django.db.models.functions import Coalesce, TruncMonth
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from finance.models import Transaction
from finance.serializers import TransactionSerializer


class DashboardSummaryView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        transactions = Transaction.objects.filter(user=request.user, is_deleted=False)
        income_sum = transactions.filter(type=Transaction.TransactionType.INCOME).aggregate(total=Coalesce(Sum("amount"), Value(0), output_field=DecimalField()))
        expense_sum = transactions.filter(type=Transaction.TransactionType.EXPENSE).aggregate(total=Coalesce(Sum("amount"), Value(0), output_field=DecimalField()))
        category_totals = (
            transactions.values("category", "type")
            .annotate(total=Coalesce(Sum("amount"), Value(0), output_field=DecimalField()))
            .order_by("category", "type")
        )
        recent_activity = TransactionSerializer(transactions.order_by("-date", "-created_at")[:10], many=True).data
        monthly_trends_queryset = (
            transactions.annotate(month=TruncMonth("date"))
            .values("month", "type")
            .annotate(total=Coalesce(Sum("amount"), Value(0), output_field=DecimalField()))
            .order_by("month", "type")
        )

        monthly_trends = []
        for item in monthly_trends_queryset:
            monthly_trends.append(
                {
                    "month": item["month"].strftime("%Y-%m"),
                    "type": item["type"],
                    "total": item["total"],
                }
            )

        data = {
            "total_income": income_sum["total"],
            "total_expense": expense_sum["total"],
            "net_balance": income_sum["total"] - expense_sum["total"],
            "category_totals": list(category_totals),
            "recent_activity": recent_activity,
            "monthly_trends": monthly_trends,
        }
        return Response(data)
