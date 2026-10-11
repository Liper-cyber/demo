class OrderItem:
    def __init__(self, order_item_id , product_id , order_id , size_id , quantity, price):
        self.order_item_id = order_item_id
        self.product_id = product_id
        self.order_id = order_id
        self.size_id = size_id
        self.quantity = quantity
        self.price = price
        