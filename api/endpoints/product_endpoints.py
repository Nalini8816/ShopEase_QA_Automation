
class ProductEndpoints:

    # Get all products
    GET_ALL_PRODUCTS = "/products"

    # Get a single product by ID
    GET_PRODUCT_BY_ID = "/products/1"

    # Search products
    SEARCH_PRODUCTS = "/products/search"

    # Get products with pagination
    GET_PRODUCTS_WITH_LIMIT = "/products?limit=10"

    # Get an invalid product
    GET_INVALID_PRODUCT = "/products/999999"
