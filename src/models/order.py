class Order:
    def __init__(self, order_id , order_date , user_id):
        self.order_id = order_id
        self.order_date = order_date
        self.user_id = user_id

        self.items = []
        self.total_price = 0
        self.last_name = None
        self.first_name = None
        self.middle_name = None 

    def _calculate_total_sum(self):
        """Считает сумму всего заказа"""
        total_sum = 0
        for item in self.items:
            subtotal = item.price * item.quantity
            total_sum += subtotal
        return total_sum