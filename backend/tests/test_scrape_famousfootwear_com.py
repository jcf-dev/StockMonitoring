from api.scrapers import scrape_website


def test_famousfootwear_com_product_available():
    link = 'https://www.famousfootwear.com/product/nike-womens-victori-one-slide-sandal-1049974/black-artic-pink-91768'
    product = scrape_website(link)
    if product:
        assert product['product_name'] == "Women's Victori One Slide Sandal"
        # assert product['currency'] == "$"
        # assert product['price'] == "16.00"
        # assert product['size'] is None
        # assert product['color'] == "White"
        # assert product['sku'] == "1544090"
        # assert product['is_available']
    assert product

