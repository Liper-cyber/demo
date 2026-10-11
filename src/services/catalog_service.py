from src.repository.products_repository import ProductsRepository
from src.services.discount_services import apply_discount
from src.models.product import Product
from src.utils.style import LOWCOUNT

def get_catalog():
    products = ProductsRepository().get_products()
    ordered_id_products = ProductsRepository().get_ordered_products_last_mouth()

    for product in products:
        product.final_price = apply_discount(
            product.price,
            product.product_id,
            ordered_id_products
        )
        product.highlight = check_low_quantity(product.total_qantity)
    return products

def check_low_quantity(product_quantity):
    if product_quantity <= 50:
        return LOWCOUNT
    else:
        return None
