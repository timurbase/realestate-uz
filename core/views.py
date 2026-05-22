import json
from django.shortcuts import render
from django.http import JsonResponse
from .models import Region, District, PropertyType, PredictionResult
from .forms import PredictionForm, CompareForm
from .prediction import PricePredictionEngine
from .utils import format_price


def home_view(request):
    """Bosh sahifa"""
    regions = Region.objects.all()
    total_regions = regions.count()

    if regions.exists():
        avg_price = sum(float(r.avg_price_sqm) for r in regions) / total_regions
        avg_growth = sum(r.growth_rate for r in regions) / total_regions
        top_regions = regions.order_by('-growth_rate')[:5]
    else:
        avg_price = 0
        avg_growth = 0
        top_regions = []

    context = {
        'total_regions': total_regions,
        'avg_price': format_price(avg_price),
        'avg_growth': round(avg_growth, 1),
        'top_regions': top_regions,
        'regions': regions,
    }
    return render(request, 'home.html', context)


def predict_view(request):
    """Prognoz sahifasi"""
    prediction = None

    if request.method == 'POST':
        form = PredictionForm(request.POST)
        if form.is_valid():
            # Prognoz engine'ni ishga tushirish
            engine = PricePredictionEngine(
                current_price_sqm=form.cleaned_data['current_price'],
                area=form.cleaned_data['area'],
                demand=form.cleaned_data['demand'],
                supply=form.cleaned_data['supply'],
                inflation_rate=form.cleaned_data['inflation_rate'],
                currency_impact=form.cleaned_data['currency_impact'],
            )

            prediction = engine.get_full_prediction()

            # Natijani bazaga saqlash
            PredictionResult.objects.create(
                region=form.cleaned_data['region'],
                district=form.cleaned_data.get('district'),
                property_type=form.cleaned_data['property_type'],
                area=form.cleaned_data['area'],
                current_price_sqm=form.cleaned_data['current_price'],
                demand=form.cleaned_data['demand'],
                supply=form.cleaned_data['supply'],
                inflation_rate=form.cleaned_data['inflation_rate'],
                currency_impact=form.cleaned_data['currency_impact'],
                price_3m=prediction['price_3m'],
                price_6m=prediction['price_6m'],
                price_12m=prediction['price_12m'],
                total_current=prediction['total_current'],
                total_3m=prediction['total_3m'],
                total_6m=prediction['total_6m'],
                total_12m=prediction['total_12m'],
                recommendation_seller=prediction['seller_recommendation']['message'],
                recommendation_buyer=prediction['buyer_recommendation']['message'],
            )

            # Chart.js uchun JSON
            prediction['chart_labels'] = json.dumps([d['label'] for d in prediction['monthly_data']])
            prediction['chart_prices'] = json.dumps([d['price_sqm'] for d in prediction['monthly_data']])
            prediction['chart_totals'] = json.dumps([d['total'] for d in prediction['monthly_data']])

            # Formatted prices
            prediction['formatted'] = {
                'current': format_price(prediction['current_price_sqm']),
                'total_current': format_price(prediction['total_current']),
                'price_3m': format_price(prediction['price_3m']),
                'price_6m': format_price(prediction['price_6m']),
                'price_12m': format_price(prediction['price_12m']),
                'total_3m': format_price(prediction['total_3m']),
                'total_6m': format_price(prediction['total_6m']),
                'total_12m': format_price(prediction['total_12m']),
            }
    else:
        form = PredictionForm()

    context = {
        'form': form,
        'prediction': prediction,
    }
    return render(request, 'predict.html', context)


def compare_view(request):
    """Hududlarni taqqoslash"""
    comparison = None

    if request.method == 'POST':
        form = CompareForm(request.POST)
        if form.is_valid():
            selected_regions = form.cleaned_data['regions']
            comparison = {
                'regions': [],
                'labels': [],
                'prices': [],
                'growth_rates': [],
                'demand_indices': [],
                'supply_indices': [],
            }

            for region in selected_regions:
                comparison['regions'].append(region)
                comparison['labels'].append(region.name)
                comparison['prices'].append(float(region.avg_price_sqm))
                comparison['growth_rates'].append(region.growth_rate)
                comparison['demand_indices'].append(region.demand_index)
                comparison['supply_indices'].append(region.supply_index)

            comparison['chart_labels'] = json.dumps(comparison['labels'])
            comparison['chart_prices'] = json.dumps(comparison['prices'])
            comparison['chart_growth'] = json.dumps(comparison['growth_rates'])
            comparison['chart_demand'] = json.dumps(comparison['demand_indices'])
            comparison['chart_supply'] = json.dumps(comparison['supply_indices'])
    else:
        form = CompareForm()

    context = {
        'form': form,
        'comparison': comparison,
    }
    return render(request, 'compare.html', context)


def analytics_view(request):
    """Analitika dashboard"""
    regions = Region.objects.all()

    # Eng tez o'sayotgan hududlar
    top_growing = regions.order_by('-growth_rate')[:5]

    # Eng qimmat hududlar
    most_expensive = regions.order_by('-avg_price_sqm')[:5]

    # Eng arzon hududlar
    cheapest = regions.order_by('avg_price_sqm')[:5]

    # Chart uchun data
    all_labels = json.dumps([r.name for r in regions])
    all_prices = json.dumps([float(r.avg_price_sqm) for r in regions])
    all_growth = json.dumps([r.growth_rate for r in regions])

    # Statistika
    if regions.exists():
        total_avg = sum(float(r.avg_price_sqm) for r in regions) / regions.count()
        max_price_region = regions.order_by('-avg_price_sqm').first()
        min_price_region = regions.order_by('avg_price_sqm').first()
        max_growth_region = regions.order_by('-growth_rate').first()
    else:
        total_avg = 0
        max_price_region = None
        min_price_region = None
        max_growth_region = None

    # So'nggi prognozlar
    recent_predictions = PredictionResult.objects.all()[:10]

    context = {
        'regions': regions,
        'top_growing': top_growing,
        'most_expensive': most_expensive,
        'cheapest': cheapest,
        'all_labels': all_labels,
        'all_prices': all_prices,
        'all_growth': all_growth,
        'total_avg': format_price(total_avg),
        'max_price_region': max_price_region,
        'min_price_region': min_price_region,
        'max_growth_region': max_growth_region,
        'recent_predictions': recent_predictions,
    }
    return render(request, 'analytics.html', context)


def about_view(request):
    """Loyiha haqida"""
    return render(request, 'about.html')


def get_districts(request, region_id):
    """AJAX: Viloyatga tegishli tumanlar ro'yxati"""
    districts = District.objects.filter(region_id=region_id).values('id', 'name', 'avg_price_sqm')
    return JsonResponse(list(districts), safe=False)
