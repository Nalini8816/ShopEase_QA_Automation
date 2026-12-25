
class AddressEndpoints:

    # Get all users with address details
    GET_ALL_ADDRESSES = "/users"

    # Get a specific user's address
    GET_ADDRESS_BY_USER_ID = "/users/1"

    # Search users whose records contain addresses
    SEARCH_USERS_WITH_ADDRESSES = "/users/search?q=John"

    # Get users with pagination
    GET_ADDRESSES_WITH_LIMIT = "/users?limit=10"

    # Get an invalid user ID
    GET_INVALID_ADDRESS = "/users/999999"
