from rest_framework import serializers
from apps.tender.models import (
    Tender, TenderItem, Contractor, Bid, BidItem, ComparativeStatement, WorkOrder
)

class TenderItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = TenderItem
        fields = '__all__'

class TenderSerializer(serializers.ModelSerializer):
    items = TenderItemSerializer(many=True, read_only=True)
    
    class Meta:
        model = Tender
        fields = '__all__'

class ContractorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Contractor
        fields = '__all__'

class BidItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = BidItem
        fields = '__all__'

class BidSerializer(serializers.ModelSerializer):
    items = BidItemSerializer(many=True, read_only=True)
    
    class Meta:
        model = Bid
        fields = '__all__'

class ComparativeStatementSerializer(serializers.ModelSerializer):
    class Meta:
        model = ComparativeStatement
        fields = '__all__'

class WorkOrderSerializer(serializers.ModelSerializer):
    class Meta:
        model = WorkOrder
        fields = '__all__'

class TenderCreateFromEstimateSerializer(serializers.Serializer):
    estimate_id = serializers.IntegerField()
    tender_number = serializers.CharField(max_length=100)
    title = serializers.CharField(max_length=255)
    work_description = serializers.CharField()

