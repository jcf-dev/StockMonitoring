from api.scrapers import scrape_academy_com


def test_academy_com_product_available():
    link = 'https://www.academy.com/p/nike-mens-legend-20-short-sleeve-t-shirt?gmc_feed=t&sku=orange-medium-05-medium'
    product = scrape_academy_com(link)
    if product:
        assert product['product_name'] == "Nike Men's Legend 2.0 Short Sleeve T-shirt"
        assert product['currency'] == "$"
        assert product['size'] == "Medium"
        assert product['color'] == "Orange Medium 05"
        assert product['sku'] == "130087765"
        assert product['is_available']
    assert product


def test_academy_com_product_unavailable():
    link = 'https://www.academy.com/p/nike-mens-legend-20-short-sleeve-t-shirt?gmc_feed=t&sku=lt-fusion-red-black-large'
    product = scrape_academy_com(link)
    if product:
        assert product['product_name'] == "Nike Men's Legend 2.0 Short Sleeve T-shirt"
        assert product['currency'] == "$"
        assert product['size'] == "Large"
        assert product['color'] == "Lt Fusion Red/Black"
        assert product['sku'] == "125456458"
        assert not product['is_available']
    assert product

