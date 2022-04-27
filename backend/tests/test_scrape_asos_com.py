from api.scrapers import scrape_website


def test_asos_com_product_available():
    link = "https://www.asos.com/us/adidas-originals/adidas-originals-ozweego-sneakers-in-metal-gray/prd/201389334?clr=gray&colourWayId=201389335&cid=7113"
    product = scrape_website(link)
    if product:
        assert (
            product["product_name"] == "adidas Originals Ozweego sneakers in metal gray"
        )
        assert product["currency"] == "$"
        assert product["price"] == "110.00"
        assert product["size"] is None
        assert product["color"] == "Gray"
        assert product["sku"] == "113104122"
        assert product["is_available"]
    assert product


def test_academy_com_product_unavailable():
    link = "https://www.asos.com/us/nike/nike-essential-stripe-3-pack-socks-in-white-with-blue-logo/prd/13159718?affid=26521&freelisting=yes"
    product = scrape_website(link)
    if product:
        assert (
            product["product_name"]
            == "Nike Essential stripe 3 pack socks in white with blue logo"
        )
        # assert product['currency'] == "$"
        # assert product["price"] == "9.75"
        # assert product['size'] is None
        # assert product['color'] is None
        # assert product['sku'] is None
        assert not product["is_available"]
    assert product
