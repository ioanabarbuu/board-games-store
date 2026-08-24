from flask import Blueprint, render_template, session, request, redirect
from ..model.products import get_product_by_id
cart_pages = Blueprint("cart", __name__)

def get_cart_items():
    cart = session.get("cart", {})
    produse = []
    total = 0
    for id_produs in cart:
        cantitate = cart[id_produs]
        produs = get_product_by_id(int(id_produs))
        if produs != None:
            subtotal = produs["price"] * cantitate
            total = total + subtotal

            produse.append({
                "id": produs["id"],
                "name": produs["name"],
                "price": produs["price"],
                "image": produs["image"],
                "qty": cantitate,
                "subtotal": subtotal
            })
    return produse, total

@cart_pages.route("/cart")
def view_cart():
    produse, total = get_cart_items()
    return render_template("cart.html", items=produse, total=total)

@cart_pages.route("/cart/add-item")
def add_item():
    id_produs = request.args.get("id")
    if id_produs == None:
        return redirect("/")
    produs = get_product_by_id(int(id_produs))
    if produs == None:
        return redirect("/")
    cart = session.get("cart", {})
    if id_produs in cart:
        cart[id_produs] = cart[id_produs] + 1
    else:
        cart[id_produs] = 1
    session["cart"] = cart
    return redirect("/")


@cart_pages.route("/cart/remove-item")
def remove_item():
    id_produs = request.args.get("id")
    if id_produs == None:
        return redirect("/cart")
    cart = session.get("cart", {})
    if id_produs in cart:
        cart.pop(id_produs)
    session["cart"] = cart
    return redirect("/cart")