
class WishlistManager:
    """
    Manage wishlist products locally.
    This is not a real backend Wishlist API.
    """

    def __init__(self):
        self.wishlist = []

    def add_product(self, product_id):
        """Add a product if it is not already present."""

        if product_id in self.wishlist:
            return False

        self.wishlist.append(product_id)
        return True

    def get_wishlist(self):
        """Return all wishlist product IDs."""

        return self.wishlist.copy()

    def remove_product(self, product_id):
        """Remove a product from the wishlist."""

        if product_id not in self.wishlist:
            return False

        self.wishlist.remove(product_id)
        return True

    def get_wishlist_count(self):
        """Return the total number of wishlist products."""

        return len(self.wishlist)

    def clear_wishlist(self):
        """Remove all products from the wishlist."""

        self.wishlist.clear()
