from api.scrapers import scrape_website


def test_famousfootwear_com_product_available():
    link = 'https://www.kohls.com/product/prd-3687574/womens-nike-elemental-fitness-gloves.jsp?skuid=27718796&CID=shopping15&utm_campaign=FITNESS%20EQUIPMENT&utm_medium=CSE&utm_source=google&utm_product=27718796&utm_campaignid=9733267333&gclid=CjwKCAiApfeQBhAUEiwA7K_UH-YkilC-m_7oS4v1UxOQQeTUE-xA_y4j42VzeW9XRhvOTbJ3Lc1MWRoCMeEQAvD_BwE&gclsrc=aw.ds'
    product = scrape_website(link)
    if product:
        assert product['product_name'] == "Women's Nike Elemental Fitness Gloves"
        # assert product['currency'] == "$"
        # assert product['price'] == "16.00"
        # assert product['size'] is None
        # assert product['color'] == "White"
        # assert product['sku'] == "1544090"
        # assert product['is_available']
    assert product

