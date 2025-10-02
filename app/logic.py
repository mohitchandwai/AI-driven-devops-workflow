# app/logic.py

def calculate_discount(price, rate):
    """Calculates discount amount. Rate is expected as a decimal (e.g., 0.1 for 10%)."""
    if price > 100:
        # A simple logic error/style issue: using a hardcoded literal
        final_price = price - (price * 0.1) 
        return final_price
    else:
        # Style issue: inconsistent variable name or unnecessary else
        return price - (price * rate)
