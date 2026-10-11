from src.services.discount_services import get_pervious_mouth_range as dat
from src.repository.db import db_connect
from src.models.product import Product

class ProductsRepository:
    def __init__(self):
        pass

    def get_products(self , last_id=0 , category=None , text_search = None , filter_price=None):
        conn = db_connect()
        sql = """SELECT p.product_id , p.category, p.product_name , p.description ,
                    p.composition , p.manufacturer , p.price , p.subcategory , p.image_path,
                    COALESCE(SUM(st.quantity_available),0) as total_quantity
                    FROM products p
                    JOIN stock_items st ON st.product_id = p.product_id
                    GROUP BY p.product_id , p.category , p.subcategory , p.image_path , p.product_name , p.description ,p.composition , p.manufacturer , p.price
                    ORDER BY p.product_id"""
        with conn.cursor() as cur:
            cur.execute(sql)
            rows = cur.fetchall()

        products = []
        for row in rows:
            product = Product(
                product_id = row[0],
                category = row[1],
                product_name = row[2],
                description = row[3],
                composition = row[4],
                manufacturer = row[5],
                price = row[6],
                subcategory = row[7],
                image_path = row[8]
            )

            product.total_qantity = row[9]
            products.append(product)
        return products
            


    def get_ordered_products_last_mouth(self):
        start_date , end_date = dat()
        print(start_date ,end_date)
        connect = db_connect()
        with connect.cursor() as cur:
            cur.execute("""SELECT DISTINCT oi.order_id FROM order_items oi
                            JOIN orders o ON oi.order_id = o.order_id
                            WHERE o.order_date >= %s AND o.order_date <= %s""", (start_date, end_date))
            rows = cur.fetchall()
           
        return {row[0] for row in rows}

