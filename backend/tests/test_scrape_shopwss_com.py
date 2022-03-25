from api.scrapers import scrape_website


def test_shopwss_com_product_available():
    link = 'https://www.shopwss.com/products/bv1171_100?gclid=Cj0KCQiAr5iQBhCsARIsAPcwRONedtZSF8zpm-ye5nuZvqbBDGrdLWFN96YEjBD6WOFcoT69Dh6Ys1kaAmqjEALw_wcB&variant=31436487786551'
    product = scrape_website(link)
    if product:
        assert product['product_name'] == "AIR MAX LTD 3 - MENS"
        # assert product['currency'] == "$"
        # assert product['price'] == "16.00"
        # assert product['size'] is None
        # assert product['color'] == "White"
        # assert product['sku'] == "1544090"
        # assert product['is_available']
    assert product

