from api.scrapers import scrape_website


def test_macys_com_product_available():
    link = "https://www.macys.com/shop/product/nike-womens-court-legacy-slip-on-casual-sneakers-from-finish-line?ID=11303912&pla_country=US&CAGPSPN=pla"
    product = scrape_website(link)
    if product:
        assert (
            product["product_name"]
            == "Women's Court Legacy Slip-On Casual Sneakers from Finish Line"
        )
        # assert product['currency'] == "$"
        # assert product['price'] == "16.00"
        # assert product['size'] is None
        # assert product['color'] == "White"
        # assert product['sku'] == "1544090"
        # assert product['is_available']
    assert product
