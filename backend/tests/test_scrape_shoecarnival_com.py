from api.scrapers import scrape_website


def test_shoecarnival_com_product_available():
    link = 'https://www.shoecarnival.com/womens_nike_court_legacy_slip-on_sneakers/67-2234234.html'
    product = scrape_website(link)
    if product:
        assert product['product_name'] == "Women's Nike Court Legacy Slip-On Sneakers"
        # assert product['currency'] == "$"
        # assert product['price'] == "16.00"
        # assert product['size'] is None
        # assert product['color'] == "White"
        # assert product['sku'] == "1544090"
        # assert product['is_available']
    assert product

