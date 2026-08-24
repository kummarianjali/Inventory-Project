from django.db import router
from django.urls import path,include
from rest_framework.routers import DefaultRouter
from .views import (dashboard,product_list,product_detail,
                    ProductCreateView,ProductUpdateView,ProductDeleteView,ProductViewSet,
                    ProductListCreateAPIView,ProductDetailAPIView)
router = DefaultRouter()
router.register('products',ProductViewSet)

urlpatterns=[
    path('dashboard/',dashboard,name='total_products'),
    path('product_list/',product_list,name='list_products'),
    path('product_detail/<int:Id>',product_detail,name='product_detail'),
    path('product/add/',ProductCreateView.as_view(),name='product_add'),
    path('product/update/<int:pk>/', ProductUpdateView.as_view(), name='product_update'),
    path('product/delete/<int:pk>/', ProductDeleteView.as_view(), name='product_delete'),
    path('api/list_create',ProductListCreateAPIView.as_view(),name='api_list'),
    path('api/detail/<int:pk>/',ProductDetailAPIView.as_view(),name='api_detail'),
    path('api/', include(router.urls))
]
urlpatterns+=router.urls

