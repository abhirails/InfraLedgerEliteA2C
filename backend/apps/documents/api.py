from rest_framework import serializers, status
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Document, DocumentLineItem, DocumentPage
from .tasks import process_document_pipeline

class DocumentLineItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = DocumentLineItem
        fields = '__all__'

class DocumentSerializer(serializers.ModelSerializer):
    line_items = DocumentLineItemSerializer(many=True, read_only=True)
    file_url = serializers.SerializerMethodField()

    class Meta:
        model = Document
        fields = ['id', 'tenant', 'uploaded_by', 'file', 'file_url', 'document_type', 'status', 'created_at', 'line_items']
        read_only_fields = ['status', 'uploaded_by']

    def get_file_url(self, obj):
        return obj.file.url if obj.file else None

    def validate_file(self, value):
        # 1. Check Extension
        ext = value.name.split('.')[-1].lower()
        if ext != 'pdf':
            raise serializers.ValidationError("Only PDF files are supported.")
        
        # 2. Check Size (e.g. 20MB limit)
        if value.size > 20 * 1024 * 1024:
            raise serializers.ValidationError("File size exceeds 20MB limit.")
            
        return value

class DocumentUploadView(APIView):
    def post(self, request):
        serializer = DocumentSerializer(data=request.data)
        if serializer.is_valid():
            doc = serializer.save(
                uploaded_by=request.user if request.user.is_authenticated else None,
                status='UPLOADED'
            )
            
            # Trigger Async Pipeline
            process_document_pipeline.delay(doc.id)

            return Response({
                "message": "Document uploaded and processing started",
                "document": serializer.data
            }, status=status.HTTP_201_CREATED)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class DocumentDetailView(APIView):
    def get(self, request, pk):
        try:
            doc = Document.objects.get(pk=pk)
            serializer = DocumentSerializer(doc)
            return Response(serializer.data)
        except Document.DoesNotExist:
            return Response({"error": "Document not found"}, status=status.HTTP_404_NOT_FOUND)

    def patch(self, request, pk):
        # Allow updating line items (human-in-the-loop)
        # This is simplified; in production, you'd likely have a separate LineItem bulk update endpoint
        return Response({"message": "Update logic not implemented in MVP"}, status=status.HTTP_501_NOT_IMPLEMENTED)
