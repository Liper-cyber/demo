from datetime import date ,  timedelta
from config import TODAY

def get_pervious_mouth_range():
    """Вернет (начало, конец) предедущего календарного месяца"""
    today = TODAY
    first_day_this_miunth = today.replace(day=1)
    last_day_prev_month = first_day_this_miunth - timedelta(days=1)
    first_day_prev_mouth = last_day_prev_month.replace(day=1)
    return first_day_prev_mouth , first_day_this_miunth


def apply_discount(price , produсt_id , ordered_product_id):
    if produсt_id not in ordered_product_id:
        return price * 0.75
    return price

