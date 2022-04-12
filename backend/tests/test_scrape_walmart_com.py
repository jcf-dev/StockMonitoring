from api.scrapers import scrape_website


def test_walmart_com_product_available():
    link = "https://www.walmart.com/ip/Nature-s-Nutrition-Ashwagandha-Root-Powder-1300mg-60-Capsules/588324089"
    product = scrape_website(link)
    if product:
        assert (
            product["product_name"]
            == "Nature's Nutrition Ashwagandha Root Powder, 1300mg, 60 Capsules"
        )
        # assert product['currency'] == "$"
        # assert product['price'] == "16.00"
        # assert product['size'] is None
        # assert product['color'] == "White"
        # assert product['sku'] == "1544090"
        # assert product['is_available']
    assert product
