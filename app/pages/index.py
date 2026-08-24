from flask import Blueprint, render_template, request, abort
from ..model.products import get_all_products, get_product_by_id


index_pages = Blueprint("index", __name__)


@index_pages.route("/")
def index():
    produse = get_all_products()
    categorie = request.args.get("cat", "")
    categorie = categorie.strip()
    categorie = categorie.lower()

    if categorie != "":
        produse_filtrate = []
        for produs in produse:
            cat_produs = produs.get("category", "")
            cat_produs = cat_produs.lower()
            if cat_produs == categorie:
                produse_filtrate.append(produs)
        produse = produse_filtrate

    sortare = request.args.get("sort", "")
    sortare = sortare.strip()
    sortare = sortare.lower()
    if sortare == "price_asc":
        produse = sorted(produse, key=lambda produs: produs.get("price", 0))
    if sortare == "price_desc":
        produse = sorted(produse, key=lambda produs: produs.get("price", 0), reverse=True)
    return render_template("index.html", products=produse)


@index_pages.route("/product/<int:product_id>")
def product_page(product_id):
    produs = get_product_by_id(product_id)
    if produs == None:
        abort(404)
    return render_template("product.html", product=produs)


@index_pages.route("/contact")
def contact_page():
    return render_template("contact.html")