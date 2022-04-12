from api.scrapers import scrape_website


def test_asos_com_product_available():
    link = "https://www.asos.com/us/nike/nike-essential-stripe-3-pack-socks-in-white-with-blue-logo/prd/13159718?affid=26521&freelisting=yes"
    product = scrape_website(link)
    if product:
        assert (
            product["product_name"]
            == "Nike Essential stripe 3 pack socks in white with blue logo"
        )
        assert product["currency"] == "$"
        assert product["price"] == "16.00"
        assert product["size"] is None
        assert product["color"] == "White"
        assert product["sku"] == "1544090"
        # assert product['is_available']
    assert product


# def test_academy_com_product_unavailable():
#     link = 'https://www.academy.com/p/nike-mens-legend-20-short-sleeve-t-shirt?gmc_feed=t&sku=lt-fusion-red-black-large'
#     product = _scrape_academy_com(link)
#     if product:
#         assert product['product_name'] == "Nike Men's Legend 2.0 Short Sleeve T-shirt"
#         assert product['currency'] == "$"
#         assert product['size'] == "Large"
#         assert product['color'] == "Lt Fusion Red/Black"
#         assert product['sku'] == "125456458"
#         assert not product['is_available']
#     assert product
