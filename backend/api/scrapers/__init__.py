import tldextract

from .academy_com import _scrape_academy_com
from .asos_com import _scrape_asos_com


_scrapers = {
    'academy.com': _scrape_academy_com,
    'asos.com':   _scrape_asos_com,
}


def scrape_website(product_link, **kwargs):
    domain = tldextract.extract(product_link).registered_domain
    product_info = _scrapers[domain](product_link)
    return product_info
