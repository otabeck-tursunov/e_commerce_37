from django.contrib import admin
from django.urls import path, include

from django.conf.urls.static import static
from django.conf import settings

from main.views import *

urlpatterns = [
    path('admin/', admin.site.urls),
    path('auth/', include('users.urls')),
    path('', HomeView.as_view(), name="home"),
    path('<slug:slug>/', CategoryDetailsView.as_view(), name="category-details"),
    path('products/', ProductsView.as_view(), name="products"),

]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
