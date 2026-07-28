import django_filters
from .models import product

class ProductFilter(django_filters.FilterSet):
    name = django_filters.CharFilter(lookup_expr='iexact')
    Keyword = django_filters.filters.CharFilter(field_name="name",lookup_expr='icontains')
    min_price = django_filters.filters.NumberFilter(field_name="price" or 0,lookup_expr='gte')
    max_price = django_filters.filters.NumberFilter(field_name="price" or 10000,lookup_expr='lte')

    class Meta:
        model = product
        fields = ['name' , 'brand', 'id' ]