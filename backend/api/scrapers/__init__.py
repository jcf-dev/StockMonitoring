import tldextract

from .academy_com import _scrape_academy_com
from .asos_com import _scrape_asos_com
from .dickssportinggoods_com import _scrape_dickssportinggoods_com
from .famousfootwear_com import _scrape_famousfootwear_com
from .kohls_com import _scrape_kohls_com
from .macys_com import _scrape_macys_com
from .proozy_com import _scrape_proozy_com
from .shoecarnival_com import _scrape_shoecarnival_com
from .shopwss_com import _scrape_shopwss_com
from .walmart_com import _scrape_walmart_com


_scrapers = {
    'academy.com': _scrape_academy_com,
    'asos.com':   _scrape_asos_com,
    'dickssportinggoods.com': _scrape_dickssportinggoods_com,
    'famousfootwear.com': _scrape_famousfootwear_com,
    'kohls.com': _scrape_kohls_com,
    'macys.com': _scrape_macys_com,
    'proozy.com': _scrape_proozy_com,
    'shoecarnival.com': _scrape_shoecarnival_com,
    'shopwss.com': _scrape_shopwss_com,
    'walmart.com': _scrape_walmart_com,
}


def scrape_website(product_link, **kwargs):
    domain = tldextract.extract(product_link).registered_domain
    product_info = _scrapers[domain](product_link)
    return product_info
