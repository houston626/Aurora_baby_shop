from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

from catalog import views as catalog_views
from catalog.views import category_filter, product_detail, set_language
from home.views import index
from announcements.views import announcement_detail
from home import views
urlpatterns = [
    path('admin/', admin.site.urls),
    path('set_language/<str:lang_code>/', set_language, name='set_language'),
    path('catalog/<str:sku>/', product_detail, name='product_detail'),
    path('', index, name='index'),
    path('category/<slug:slug>/', category_filter, name='category_filter'),
    path('add-to-cart/<int:product_id>/', catalog_views.add_to_cart_view, name='add_to_cart'),
    path('remove-from-cart/<int:product_id>/', catalog_views.remove_from_cart_view, name='remove_from_cart'),
    path('clear-cart/', catalog_views.clear_cart_view, name='clear_cart'),
    path('cart-count/', catalog_views.cart_count_view, name='cart_count'),
    path('order/', catalog_views.order_page_view, name='order_page'),
    path('about/', views.about, name='about'),
    path('ckeditor5/', include('django_ckeditor_5.urls')),
    path('<slug:slug>/', announcement_detail, name='announcement_detail'),
    
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
