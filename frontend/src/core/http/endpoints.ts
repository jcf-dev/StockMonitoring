enum Endpoints {
  AUTH_LOGIN = "/auth/login/",
  AUTH_LOGOUT = "/auth/logout/",
  AUTH_REGISTER = "/auth/register/",
  AUTH_REGISTER_ACCOUNT_CONFIRM_EMAIL = "/auth/register/account-confirm-email/",
  AUTH_REGISTER_RESEND_EMAIL = "/auth/register/resend-email/",
  AUTH_REGISTER_VERIFY_EMAIL = "/auth/register/verify-email/",
  AUTH_PASSWORD_CHANGE = "/auth/password/change/",
  AUTH_PASSWORD_RESET = "/auth/password/reset/",
  AUTH_PASSWORD_RESET_CONFIRM = "/auth/password/reset/confirm/",
  AUTH_TOKEN_VERIFY = "/auth/token/verify/",
  AUTH_TOKEN_REFRESH = "/auth/token/refresh/",
  AUTH_USER = "/auth/user/",
  PRODUCT_LINK = "/product-links/",
  PRICE_CURRENCY = "/price-currency/",
  SCRAPE_LOG = "/scrape-log/",
  SCRAPE_SCHEDULE = "/scrape-schedule/",
  USERS = "/users/",
}

export default Endpoints;
