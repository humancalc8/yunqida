# core/urls.py
from django.urls import path
from django.views.generic import RedirectView

from . import views, ai_views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('solutions/', views.solutions, name='solutions'),
    path('products/', views.products, name='products'),
    path('products/<slug:slug>/', views.product_detail, name='product_detail'),
    path('contact/', views.contact, name='contact'),
    path('services/', views.services, name='services'),

    # 'works' is the name base.html checks for the active "Projects" link;
    # 'works_done' is kept so any old {% url 'works_done' %} still works.
    path('works-done/', views.works_done, name='works'),
    path('works-done/', views.works_done, name='works_done'),

    path('api/product-search/', views.product_search, name='product_search'),

    # AI engineer assistant
    path('api/engineer-chat/', ai_views.engineer_chat, name='engineer_chat'),

    path('faq/', views.faq, name='faq'),
    path('search/', views.search_results, name='search_results'),

    # Blogs (News was removed from the menu). Old /news/ links redirect here.
    path('blogs/', views.blog_list, name='blog_list'),
    path('blogs/<slug:slug>/', views.blog_detail, name='blog_detail'),
    path('news/', RedirectView.as_view(pattern_name='blog_list', permanent=True)),
    path('news/<slug:slug>/', RedirectView.as_view(pattern_name='blog_detail', permanent=True)),
    path('privacy/', views.privacy, name='privacy'),
    # base.html links to {% url 'privacy' %} (falls back to /privacy-policy/).
    # Add your privacy view here when it exists:
    # path('privacy-policy/', views.privacy, name='privacy'),
]