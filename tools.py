"""The 10 store tools. Each one calls a FastAPI backend endpoint."""
import os
from contextvars import ContextVar
from typing import Any

import requests
from dotenv import load_dotenv

load_dotenv()
BASE_URL = os.getenv("BACKEND_URL", "http://127.0.0.1:8000").rstrip("/")

# Set by the agent so a customer can only use their own cart.
current_customer: ContextVar[str] = ContextVar("current_customer", default="")


def _request(method: str, path: str, **kwargs: Any) -> dict:
    """Send a request to the backend and return the result or the error."""
    try:
        response = requests.request(method, f"{BASE_URL}{path}", timeout=15, **kwargs)
        data = response.json() if response.content else None
    except (requests.RequestException, ValueError) as error:
        return {"ok": False, "error": str(error)}
    if not response.ok:
        return {"ok": False, "status": response.status_code, "error": data}
    return {"ok": True, "data": data}


def list_categories() -> dict:
    """List all store categories."""
    return _request("GET", "/categories/")


def search_products(keyword: str = "", category_id: int = 0, in_stock_only: bool = False) -> dict:
    """Search products by name or category.

    Args:
        keyword: Part of the product name, in English.
        category_id: Category ID, or 0 for all categories.
        in_stock_only: Return only products that are in stock.
    """
    params: dict = {}
    if keyword:
        params["keyword"] = keyword
    if category_id:
        params["category_id"] = category_id
    if in_stock_only:
        params["in_stock_only"] = "true"
    return _request("GET", "/products/", params=params)


def get_product_details(product_id: int) -> dict:
    """Get the details, price and stock of one product.

    Args:
        product_id: Product ID.
    """
    return _request("GET", f"/products/{product_id}/")


def get_customer_cart(customer_name: str) -> dict:
    """Show the customer's cart and total.

    Args:
        customer_name: The customer's WhatsApp ID.
    """
    return _request("GET", f"/cart/{current_customer.get() or customer_name}/")


def add_item_to_cart(customer_name: str, product_id: int, quantity: int = 1) -> dict:
    """Add a product to the customer's cart.

    Args:
        customer_name: The customer's WhatsApp ID.
        product_id: Product ID.
        quantity: Number of units.
    """
    body = {
        "customer_name": current_customer.get() or customer_name,
        "product_id": product_id,
        "quantity": quantity,
    }
    return _request("POST", "/cart/items/", json=body)


def remove_cart_item(item_id: int) -> dict:
    """Remove one line from the cart.

    Args:
        item_id: Cart line ID, taken from get_customer_cart.
    """
    return _request("DELETE", f"/cart/items/{item_id}/")


def clear_customer_cart(customer_name: str) -> dict:
    """Empty the customer's cart.

    Args:
        customer_name: The customer's WhatsApp ID.
    """
    return _request("DELETE", f"/cart/{current_customer.get() or customer_name}/")


def checkout_cart(customer_name: str, shipping_address: str) -> dict:
    """Confirm the order and reduce stock.

    Args:
        customer_name: The customer's WhatsApp ID.
        shipping_address: Delivery address given by the customer.
    """
    body = {
        "customer_name": current_customer.get() or customer_name,
        "shipping_address": shipping_address,
    }
    return _request("POST", "/orders/checkout/", json=body)


def track_order(order_id: int) -> dict:
    """Get the status of an order.

    Args:
        order_id: Order number.
    """
    return _request("GET", f"/orders/{order_id}/")


def cancel_order(order_id: int) -> dict:
    """Cancel an active order and return its quantities to stock.

    Args:
        order_id: Order number.
    """
    return _request("PUT", f"/orders/{order_id}/cancel/")


ALL_TOOLS = [
    list_categories, search_products, get_product_details, get_customer_cart,
    add_item_to_cart, remove_cart_item, clear_customer_cart, checkout_cart,
    track_order, cancel_order,
]
