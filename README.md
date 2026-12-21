# Discount My Groceries

A web app that lets South African shoppers compare grocery prices and promotions across supermarkets in one place, instead of searching each catalogue and website separately.

Supported retailers: Checkers, Makro, Pick n Pay, Shoprite and Woolworths.

## Features

- **Product search:** find a product and see prices and promotions grouped by supermarket.
- **Receiptify:** build a shopping list with autosuggestions and render it as a till-slip image.
- **Near me:** view supermarkets on a map. The Google Maps API key stays on the server behind a proxy endpoint.
- **Scrapers:** Selenium-based collection of product and promotion data from retailer websites.

## Tech stack

| Layer | Technology |
|---|---|
| Backend | Python 3.12, Django |
| Frontend | HTML, CSS, JavaScript, Bootstrap 5, jQuery |
| Database | MySQL |
| Data collection | Selenium, webdriver-manager |
| Image rendering | Pillow |
| Deployment | Docker, Gunicorn, Nginx, AWS EC2 |

## Project structure

```
dmg_django/            Project settings, URLs, WSGI/ASGI
dmg_django_app/
  modules/
    supermarket_apis/  One class per retailer (URLs and page selectors)
    extraction/        Headless browser scraper
    transformation/    Data cleaning, queries, receipt rendering
  templates/           Pages
  static/              CSS, JavaScript, images
  models.py            Supermarket, Product, Common
nginx/                 Reverse proxy configuration
```

## Database design

![Database ERD](dmg_django_app/resources/database-erd.jpg)

## Local setup

You need Python 3.12, a running MySQL server and a Google Maps Embed API key. `mysqlclient` may also need the MySQL development libraries installed on your system.

1. Clone the repository and create a virtual environment.

   ```bash
   git clone https://github.com/Sibusiso-Gumede/dmg-django.git
   cd dmg-django
   python -m venv venv
   source venv/bin/activate    # Windows: venv\Scripts\activate
   pip install -r production_requirements.txt requests
   ```

2. Create a `.env` file in the project root.

   ```env
   DMG_KEY=your-django-secret-key
   GOOGLE_MAPS_API_KEY=your-google-maps-key
   APP_HOST=localhost
   DB_NAME=dmg
   DB_USER=your-db-user
   DB_PASSWORD=your-db-password
   DB_HOST=127.0.0.1
   DB_PORT=3306
   ```

3. Create the database, then the tables.

   ```bash
   mysql -u root -p -e "CREATE DATABASE dmg;"
   python manage.py makemigrations dmg_django_app
   python manage.py migrate
   ```

4. Start the server.

   ```bash
   python manage.py runserver --insecure
   ```

   Open http://localhost:8000. The `--insecure` flag serves static files while `DEBUG` is off, and is for local use only.

A new database is empty, so search results appear only after product data has been loaded.

## Roadmap

- Mobile version of the app using Dart and Flutter.

## License

Released under the [MIT License](LICENSE).
