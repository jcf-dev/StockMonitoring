const DocMenuConfig = [
  {
    pages: [
      {
        heading: "Dashboard",
        route: "/dashboard",
        svgIcon: "media/icons/duotune/art/art002.svg",
        fontIcon: "bi-app-indicator",
      },
    ],
  },
  {
    heading: "apps",
    route: "/apps",
    pages: [
      {
        sectionTitle: "Product Link",
        route: "/product-link",
        svgIcon: "media/icons/duotune/coding/cod003.svg",
        fontIcon: "bi-printer",
        sub: [
          {
            heading: "List",
            route: "/apps/product-link/list",
          },
        ],
      },
    ],
  },
];

export default DocMenuConfig;
