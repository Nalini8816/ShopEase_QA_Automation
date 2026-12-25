
class CartManager:
    """
    Manage cart products locally.
    This is not a real backend Cart API.
    """

    def __init__(self):
        self.cart = []

    def add_product(self, product_id):
        """Add a product to the cart."""

        self.cart.append(product_id)
        return True

    def get_cart(self):
        """Return all cart product IDs."""

        return self.cart.copy()

    def remove_product(self, product_id):
        """Remove a product from the cart."""

        if product_id not in self.cart:
            return False

        self.cart.remove(product_id)
        return True

    def get_cart_count(self):
        """Return the total number of cart products."""

        return len(self.cart)

    def clear_cart(self):
        """Remove all products from the cart."""

        self.cart.clear()
