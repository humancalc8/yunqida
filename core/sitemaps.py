
from django.contrib.sitemaps import Sitemap
from django.urls import reverse

from .models import Product, BlogPost


CANONICAL_DOMAIN = "yunqida.co.ke"


class CanonicalSitemap(Sitemap):
    """Always generate HTTPS URLs on the official Yunqida domain."""

    protocol = "https"

    def get_urls(self, page=1, site=None, protocol=None, domain=None, **kwargs):
        return super().get_urls(
            page=page,
            site=site,
            protocol="https",
            domain=CANONICAL_DOMAIN,
        )


class StaticViewSitemap(CanonicalSitemap):
    changefreq = "monthly"
    priority = 0.7

    def items(self):
        return [
            "home",
            "about",
            "solutions",
            "products",
            "contact",
            "services",
            "works",
            "faq",
            "blog_list",
            "privacy",
        ]

    def location(self, item):
        return reverse(item)

    def priority(self, item):
        if item == "home":
            return 1.0
        if item in ("products", "solutions", "services"):
            return 0.9
        return 0.7

    def changefreq(self, item):
        if item in ("home", "products", "blog_list"):
            return "weekly"
        return "monthly"


class ProductSitemap(CanonicalSitemap):
    changefreq = "monthly"
    priority = 0.8

    def items(self):
        return Product.objects.all().order_by("order", "name")

    def location(self, obj):
        return reverse("product_detail", kwargs={"slug": obj.slug})


class BlogPostSitemap(CanonicalSitemap):
    changefreq = "monthly"
    priority = 0.7

    def items(self):
        return BlogPost.objects.filter(
            status="published"
        ).order_by("-published_at", "-created_at")

    def location(self, obj):
        return reverse("blog_detail", kwargs={"slug": obj.slug})

    def lastmod(self, obj):
        return obj.updated_at
