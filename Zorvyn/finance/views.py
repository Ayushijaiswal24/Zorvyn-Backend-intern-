from django.db.models import Q
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter
from .models import Transaction
from .serializers import TransactionSerializer
from core.permissions import TransactionPermission


class TransactionViewSet(viewsets.ModelViewSet):
    queryset = Transaction.objects.select_related("user").all()
    serializer_class = TransactionSerializer
    permission_classes = [IsAuthenticated, TransactionPermission]
    filter_backends = [DjangoFilterBackend, SearchFilter]
    filterset_fields = ["type", "category"]
    search_fields = ["notes", "category"]

    def get_queryset(self):
        queryset = super().get_queryset().filter(is_deleted=False)
        start_date = self.request.query_params.get("start_date")
        end_date = self.request.query_params.get("end_date")
        if start_date:
            queryset = queryset.filter(date__gte=start_date)
        if end_date:
            queryset = queryset.filter(date__lte=end_date)
        return queryset.order_by("-date", "-created_at")

    def perform_destroy(self, instance):
        instance.is_deleted = True
        instance.save()
