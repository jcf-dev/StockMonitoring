from api.scrapers import scrape_website


def test_proozy_com_product_available():
    link = 'https://www.proozy.com/products/nike-mens-club-oh-fleece-pants?variant=39774734188613&currency=USD&gclid=Cj0KCQiA0p2QBhDvARIsAACSOOP8Ud8rM10q7c9dfY0jI8rX9NFRAtW-xMD6U8bh2VF5z68bpDcUABYaAqj0EALw_wcB'
    product = scrape_website(link)
    if product:
        assert product['product_name'] == "Nike Men's Club OH Fleece Pants"
        # assert product['currency'] == "$"
        # assert product['price'] == "16.00"
        # assert product['size'] is None
        # assert product['color'] == "White"
        # assert product['sku'] == "1544090"
        # assert product['is_available']
    assert product

