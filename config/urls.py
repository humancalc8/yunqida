
from django.contrib import admin
from django.contrib.sitemaps.views import sitemap
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

from core.seo_views import robots_txt
from core.sitemaps import (
    StaticViewSitemap,
    ProductSitemap,
    BlogPostSitemap,
)


sitemaps = {
    "pages": StaticViewSitemap,
    "products": ProductSitemap,
    "blogs": BlogPostSitemap,
}


urlpatterns = [
    path("robots.txt", robots_txt, name="robots_txt"),

    path(
        "sitemap.xml",
        sitemap,
        {"sitemaps": sitemaps},
        name="sitemap",
    ),

    path("admin/", admin.site.urls),
    path("", include("core.urls")),
]


handler404 = "core.views.custom_404"


if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )
