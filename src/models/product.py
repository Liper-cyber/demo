class Product:
    def __init__(self, product_id , category , subcategory ,image_path , product_name 
                , manufacturer , description , composition , price):

        self.product_id = product_id
        self.category = category
        self.subcategory = subcategory
        self.image_path = image_path
        self.product_name = product_name
        self.manufacturer = manufacturer
        self.description = description
        self.composition = composition
        self.price = price

        #ДОп данные

        self.final_price = price
        self.total_qantity = 0
        self.highlight = None

