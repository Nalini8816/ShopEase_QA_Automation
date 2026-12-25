
class ReviewEndpoints:

    # Get all products with their reviews
    GET_ALL_PRODUCT_REVIEWS = "/products"

    # Get reviews for a specific product
    GET_REVIEWS_BY_PRODUCT_ID = "/products/1"

    # Search products and retrieve their reviews
    SEARCH_PRODUCTS_WITH_REVIEWS = "/products/search?q=phone"

    # Get products with pagination
    GET_REVIEWS_WITH_LIMIT = "/products?limit=10"

    # Get an invalid product
    GET_INVALID_PRODUCT_REVIEWS = "/products/999999"
