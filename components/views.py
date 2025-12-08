from django.shortcuts import render
from .models import Component, Processor
from django.db.models import Prefetch

def components_list(request):
    """
    Страница со списком всех компонентов с детальной информацией
    """
    # Получаем все компоненты с предзагрузкой связанных данных
    components = Component.objects.all().select_related(
        'processor_details'
    ).order_by('category', 'manufacturer', 'name')
    
    # Группируем компоненты по категориям для удобного отображения
    components_by_category = {}
    for component in components:
        category_name = component.get_category_display()
        if category_name not in components_by_category:
            components_by_category[category_name] = []
        components_by_category[category_name].append(component)
    
    context = {
        'components_by_category': components_by_category,
        'total_count': components.count(),
    }
    
    return render(request, 'components_list.html', context)