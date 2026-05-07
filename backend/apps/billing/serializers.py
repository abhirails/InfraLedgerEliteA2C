from rest_framework import serializers
from apps.billing.models import (
    MeasurementBook, MBItem, RABill, RABillItem, Deduction
)

class MBItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = MBItem
        fields = '__all__'

class MeasurementBookSerializer(serializers.ModelSerializer):
    items = MBItemSerializer(many=True, read_only=True)
    
    class Meta:
        model = MeasurementBook
        fields = '__all__'

class DeductionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Deduction
        fields = '__all__'

class RABillItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = RABillItem
        fields = '__all__'

class RABillSerializer(serializers.ModelSerializer):
    items = RABillItemSerializer(many=True, read_only=True)
    bill_deductions = DeductionSerializer(many=True, read_only=True)
    
    class Meta:
        model = RABill
        fields = '__all__'
