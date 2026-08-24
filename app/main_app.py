from flask import Flask, session
from .pages.index import index_pages
from .pages.cart import cart_pages
from .pages.checkout import checkout_pages

app = Flask(__name__, static_folder="../public",
            template_folder="../templates")
app.secret_key = "board-game-shop-secret-key-1234"
app.register_blueprint(index_pages)
app.register_blueprint(cart_pages)
app.register_blueprint(checkout_pages)

@app.context_processor
def inject_cart_count():
    cart = session.get("cart", {})
    count = 0
    for qty in cart.values():
        count = count + qty
    return {"cart_count": count}
