
from django.http import HttpResponse


def robots_txt(request):
    content = """User-agent: *
Allow: /

Disallow: /admin/
Disallow: /api/
Disallow: /search/

Sitemap: https://yunqida.co.ke/sitemap.xml
"""

    return HttpResponse(
        content,
        content_type="text/plain; charset=utf-8",
    )
