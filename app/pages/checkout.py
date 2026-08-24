import os
import json
from datetime import datetime
from flask import Blueprint, render_template, session, request, redirect
from .cart import get_cart_items

checkout_pages = Blueprint("checkout", __name__)

ORDERS_DIR = "submitted-data"

@checkout_pages.route("/checkout", methods=["GET", "POST"])
def checkout_page():
    produse, total = get_cart_items()

    if request.method == "POST":

        nume = request.form.get("full_name")
        email = request.form.get("email")
        telefon = request.form.get("phone")
        adresa = request.form.get("address")
        plata = request.form.get("payment_method")
        data_curenta = datetime.now()
        data_text = data_curenta.strftime("%Y-%m-%d %H:%M:%S")

        comanda = {}
        comanda["full_name"] = nume
        comanda["email"] = email
        comanda["phone"] = telefon
        comanda["address"] = adresa
        comanda["payment_method"] = plata
        comanda["items"] = produse
        comanda["total"] = total
        comanda["date"] = data_text

        print("Comanda noua:")
        print(comanda)
        print("Total comanda =", total)

        if os.path.exists(ORDERS_DIR) == False:
            os.makedirs(ORDERS_DIR)
        nume_fisier = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        nume_fisier = nume_fisier + ".json"
        cale = os.path.join(ORDERS_DIR, nume_fisier)
        f = open(cale, "w", encoding="utf-8")
        json.dump(comanda, f, indent=2, ensure_ascii=False)
        f.close()
        session["cart"] = {}
        return render_template("thanks.html", order=comanda)

    return render_template("checkout.html", items=produse, total=total)