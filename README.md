# Board Games Store

This project implements a small online board games store using Flask and
Bootstrap. It includes 16 products, a session-based shopping cart, checkout,
order saving, product pages, category filtering and price sorting.

## Project Structure

The application uses Flask Blueprints, with product data stored in
`app/model/products.py` and routes organized inside `app/pages/`.
Jinja2 templates are stored in `templates/`, while Bootstrap, images and custom
CSS are stored in `public/`. Submitted orders are saved as JSON files inside
`submitted-data/`.

## Main Features

Products are displayed in a responsive Bootstrap grid and can be filtered by
category or sorted by price.
The shopping cart is stored in `session["cart"]`, where each product ID is
associated with its quantity. Users can add or remove products and view the
total price.
The checkout page collects customer information and payment method. After an
order is submitted, its data is saved in a timestamped JSON file, the cart is
cleared and the user is redirected to a confirmation page.
Each product also has a dedicated page with a larger image, description,
category and an option to add it to the cart.

## Design

All pages extend a common `_layout.html` template containing the navigation bar
and footer.
Bootstrap is used for the responsive layout, cards, buttons and forms, while a
custom CSS file adds a green theme and small hover effects.
A badge in the navigation bar displays the current number of products in the
shopping cart.

## Technologies Used

- Python
- Flask 3
- Jinja2
- Bootstrap 5
- HTML
- CSS
- JSON
- Docker

## Concepts Practiced

- Flask Blueprints
- session management
- shopping cart logic
- GET and POST requests
- form processing
- responsive web design
- filtering and sorting
- JSON file storage
- Docker networking