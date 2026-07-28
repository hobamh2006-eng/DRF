from django.shortcuts import render , get_object_or_404
from rest_framework import status
from rest_framework.decorators import api_view , permission_classes
from rest_framework.response import Response
from .models import product
from .serializers import ProuductSerializer
from .filters import ProductFilter
from rest_framework.pagination import PageNumberPagination
from rest_framework.permissions import IsAuthenticated,IsAdminUser,AllowAny


# Create your views here.
@api_view(['GET'])
def get(request):
    filter_set = ProductFilter(request.GET , queryset=product.objects.all())
    count = filter_set.qs.count()
    products = product.objects.all()
    
    serializer = ProuductSerializer(filter_set.qs , many=True)
    return Response(
        {'data':serializer.data , 'عدد المنتجات':count} , 
                    status=status.HTTP_308_PERMANENT_REDIRECT
                    )


@api_view(['GET'])
def get_pk(request,pk):
    products = get_object_or_404(product,pk=pk)
    serializer = ProuductSerializer(products)
    return Response(serializer.data)



@api_view(['POST'])
@permission_classes([IsAuthenticated])
def new_product(request):
    data = request.data
    serilizer = ProuductSerializer(data=data)

    if serilizer.is_valid():
        serilizer.save(user=request.user)
        return Response(serilizer.data)
    else:
        return Response(serilizer.errors , 
                        status=status.HTTP_301_MOVED_PERMANENTLY)


@api_view(['PUT'])
@permission_classes([IsAuthenticated])
def update_product(request,pk):
    products = get_object_or_404(product,pk=pk) 

    if products.user != request.user and not request.user.is_staff:
        return Response({'تحذير':'FUCK U'},
                        status=status.HTTP_203_NON_AUTHORITATIVE_INFORMATION)
    
    serializer = ProuductSerializer(products , data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(
        serializer.data,
        status=status.HTTP_416_REQUESTED_RANGE_NOT_SATISFIABLE
        )
    else:
        return Response(status=status.HTTP_303_SEE_OTHER)


@api_view(['DELETE'])
@permission_classes([AllowAny])
def delete_product(request,pk):
    products = get_object_or_404(product,pk=pk) 

    if not request.user.is_authenticated or (
        products.user != request.user and not request.user.is_staff) :
            return Response({'تحذير':'FUCK U'},
                            status=status.HTTP_203_NON_AUTHORITATIVE_INFORMATION)

    products.delete()
    return Response({'details':'DELETEDDDDDD'},
                    status=status.HTTP_202_ACCEPTED)
    

