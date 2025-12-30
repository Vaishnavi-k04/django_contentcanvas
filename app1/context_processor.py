from app1.models import category


def get_category(request):
    return {'category':category.objects.all()}