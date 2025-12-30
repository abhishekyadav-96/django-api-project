import django_filters
from .models import Employee


class EmployeeFilter(django_filters.FilterSet):
    name = django_filters.CharFilter(field_name='name', lookup_expr='icontains')
    id_min = django_filters.CharFilter(method='filter_id_range', label='from EMP ID')
    id_max = django_filters.CharFilter(method='filter_id_range', label='to EMP ID' )

    class Meta:
        model = Employee
        fields = ['department', 'name', 'employee_id', 'id_min', 'id_max']

    def filter_id_range(self, queryset, name, value):
        if name == 'id_min':
            return queryset.filter(employee_id__gte=value)
        elif name == 'id_max':
            return queryset.filter(employee_id__lte=value)
        return queryset
    