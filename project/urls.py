from django.contrib import admin
from django.urls import path
from app import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
   path('',views.home,name='home'),
   path('login/',views.user_login,name='login'),
   path('register/',views.registration,name='register'),
   path('base/',views.dashboard,name='base'),
   path('products/',views.products_view,name='products'),
   path('cart/',views.cart,name='cart'),
   path('about/',views.about_view  ,name='about'),
   path('contact/',views.contact,name='contact'),
   path('submit/',views.submit,name='submit'),
   path('payment/',views.payment,name='payment'),
   path('payment/',views.payment,name='payment'),
   path('dashboard/',views.dashboard,name='dashboard'),

]
   


# Media files
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)