
from api.endpoints.cart_endpoints import CartEndpoints


def test_cart_endpoint_constants():

    assert CartEndpoints.GET_CART == "/carts/1"
    assert CartEndpoints.GET_INVALID_CART == "/carts/999999"
    assert CartEndpoints.CREATE_CART == "/carts/add"
    assert CartEndpoints.UPDATE_CART == "/carts/1"
    assert CartEndpoints.DELETE_CART == "/carts/1"

    print("\nCart endpoint constants validated successfully!")
