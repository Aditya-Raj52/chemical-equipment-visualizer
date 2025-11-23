from django.shortcuts import render

from rest_framework import status
from rest_framework.decorators import api_view, parser_classes
from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework.response import Response
from django.db.models import Avg
import pandas as pd
import io
from .models import EquipmentDataset, Equipment
from .serializers import EquipmentDatasetSerializer

@api_view(['POST'])
@parser_classes([MultiPartParser, FormParser])
def upload_csv(request):
    if 'file' not in request.FILES:
        return Response({'error': 'No file provided'}, status=status.HTTP_400_BAD_REQUEST)
    
    csv_file = request.FILES['file']
    
    if not csv_file.name.endswith('.csv'):
        return Response({'error': 'File must be CSV format'}, status=status.HTTP_400_BAD_REQUEST)
    
    try:
        # Read CSV using pandas
        df = pd.read_csv(io.StringIO(csv_file.read().decode('utf-8')))
        
        # Normalize column names
        df.columns = df.columns.str.strip().str.lower()
        
        # Validate required columns
        required_columns = ['equipment name', 'type', 'flowrate', 'pressure', 'temperature']
        missing_columns = [col for col in required_columns if col not in df.columns]
        
        if missing_columns:
            return Response({
                'error': f'Missing required columns: {", ".join(missing_columns)}'
            }, status=status.HTTP_400_BAD_REQUEST)
        
        # Calculate statistics
        total_count = len(df)
        avg_flowrate = df['flowrate'].mean()
        avg_pressure = df['pressure'].mean()
        avg_temperature = df['temperature'].mean()
        equipment_types = df['type'].value_counts().to_dict()
        
        # Create dataset record
        dataset = EquipmentDataset.objects.create(
            filename=csv_file.name,
            total_count=total_count,
            avg_flowrate=avg_flowrate,
            avg_pressure=avg_pressure,
            avg_temperature=avg_temperature,
            equipment_types=equipment_types
        )
        
        # Create equipment records
        equipment_list = []
        for _, row in df.iterrows():
            equipment_list.append(Equipment(
                dataset=dataset,
                name=row['equipment name'],
                equipment_type=row['type'],
                flowrate=row['flowrate'],
                pressure=row['pressure'],
                temperature=row['temperature']
            ))
        
        Equipment.objects.bulk_create(equipment_list)
        
        # Keep only last 5 datasets
        old_datasets = EquipmentDataset.objects.all()[5:]
        for old_dataset in old_datasets:
            old_dataset.delete()
        
        # Return response
        serializer = EquipmentDatasetSerializer(dataset)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    
    except Exception as e:
        return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
def get_datasets(request):
    datasets = EquipmentDataset.objects.all()[:5]
    serializer = EquipmentDatasetSerializer(datasets, many=True)
    return Response(serializer.data)

@api_view(['GET'])
def get_dataset_detail(request, dataset_id):
    try:
        dataset = EquipmentDataset.objects.get(id=dataset_id)
        serializer = EquipmentDatasetSerializer(dataset)
        return Response(serializer.data)
    except EquipmentDataset.DoesNotExist:
        return Response({'error': 'Dataset not found'}, status=status.HTTP_404_NOT_FOUND)

@api_view(['GET'])
def get_summary(request):
    total_datasets = EquipmentDataset.objects.count()
    
    if total_datasets == 0:
        return Response({
            'total_datasets': 0,
            'message': 'No datasets uploaded yet'
        })
    
    latest_dataset = EquipmentDataset.objects.first()
    
    return Response({
        'total_datasets': total_datasets,
        'latest_dataset': EquipmentDatasetSerializer(latest_dataset).data
    })

