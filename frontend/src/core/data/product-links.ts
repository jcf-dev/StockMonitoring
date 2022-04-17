interface IProductLink {
  id: number;
  store_link: string;
  store_link_domain: string;
  store_link_preview: string;
  amazon_title: string;
  amazon_link: string;
  product_name: string;
  size: string;
  color: string;
  sku: string;
  remarks: string;
  is_active: boolean;
  created_at: string;
  updated_at: string;
  owner: number;
}

const productLinks: Array<IProductLink> = [
  {
    id: 1,
    store_link:
      "https://www.academy.com/p/nike-mens-legend-20-short-sleeve-t-shirt?gmc_feed=t&sku=red-x-large",
    store_link_domain: "academy.com",
    store_link_preview: "store preview",
    amazon_title: "amazon title",
    amazon_link: "amazon link",
    product_name: "product name",
    size: "size",
    color: "color",
    sku: "sku",
    remarks: "remarks",
    is_active: true,
    created_at: "created",
    updated_at: "updated",
    owner: 1,
  },
  {
    id: 2,
    store_link:
      "https://www.asos.com/us/nike/nike-essential-stripe-3-pack-socks-in-white-with-blue-logo/prd/13159718?affid=26521&freelisting=yes",
    store_link_domain: "asos.com",
    store_link_preview: "store preview",
    amazon_title: "amazon title",
    amazon_link: "amazon link",
    product_name: "Nike Essential stripe 3 pack socks in white with blue logo",
    size: "size",
    color: "color",
    sku: "sku",
    remarks: "remarks",
    is_active: true,
    created_at: "created",
    updated_at: "updated",
    owner: 1,
  },
  {
    id: 3,
    store_link:
      "https://www.asos.com/us/nike/nike-essential-stripe-3-pack-socks-in-white-with-blue-logo/prd/13159718?affid=26521&freelisting=yes",
    store_link_domain: "asos.com",
    store_link_preview: "store preview",
    amazon_title: "amazon title",
    amazon_link: "amazon link",
    product_name: "Nike Essential stripe 3 pack socks in white with blue logo",
    size: "size",
    color: "color",
    sku: "sku",
    remarks: "remarks",
    is_active: true,
    created_at: "created",
    updated_at: "updated",
    owner: 1,
  },
  {
    id: 4,
    store_link:
      "https://www.asos.com/us/nike/nike-essential-stripe-3-pack-socks-in-white-with-blue-logo/prd/13159718?affid=26521&freelisting=yes",
    store_link_domain: "asos.com",
    store_link_preview: "store preview",
    amazon_title: "amazon title",
    amazon_link: "amazon link",
    product_name: "Nike Essential stripe 3 pack socks in white with blue logo",
    size: "size",
    color: "color",
    sku: "sku",
    remarks: "remarks",
    is_active: true,
    created_at: "created",
    updated_at: "updated",
    owner: 1,
  },
];

export { IProductLink };

export default productLinks;
