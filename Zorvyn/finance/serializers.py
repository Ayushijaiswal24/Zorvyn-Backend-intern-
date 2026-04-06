from rest_framework import serializers
from .models import Transaction


class TransactionSerializer(serializers.ModelSerializer):
    user = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model = Transaction
        fields = ["id", "user", "amount", "type", "category", "date", "notes", "created_at", "is_deleted"]
        read_only_fields = ["id", "user", "created_at", "is_deleted"]

    def create(self, validated_data):
        validated_data["user"] = self.context["request"].user
        return super().create(validated_data)

    def validate_amount(self, value):
        if value <= 0:
            raise serializers.ValidationError("Amount must be greater than zero.")
        return value

    def validate_type(self, value):
        if value not in Transaction.TransactionType.values:
            raise serializers.ValidationError("Invalid transaction type.")
        return value
