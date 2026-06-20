# Pranjal's Cafe

This is a simple cafe website built using Django.
I created this project to practice Django basics like models, views, templates, URLs, admin panel, and database connectivity.

## About the Project

Pranjal's Cafe is a basic cafe website where users can see the homepage, menu items, and checkout page. Menu items are added from the Django admin panel and displayed dynamically on the website.

## Features

* Home page with cafe design
* Navbar and smooth sections
* Background image and slider section
* Menu page
* Dynamic menu items from database
* Django admin panel for adding menu items
* Buy Now button
* Checkout page for selected item
* Responsive design for mobile and desktop

## Technologies Used

* Python
* Django
* HTML
* CSS
* JavaScript
* SQLite
* Git and GitHub

## What I Learned

While building this project, I learned:

* How to create a Django project and app
* How URL, views, and templates work
* How to create models
* How to run migrations
* How to use Django admin panel
* How to fetch data from database and show it on webpage
* How to create dynamic pages using item id
* How to push project on GitHub

## Project Setup

First clone the project:

```
git clone https://github.com/YOUR_USERNAME/pranjals-cafe.git
```

Go inside the project folder:

```
cd pranjals-cafe
```

Install Django:

```
pip install django
```

Run migrations:

```
python manage.py migrate
```

Start the server:

```
python manage.py runserver
```

Open in browser:

```
http://127.0.0.1:8000/
```

## Admin Panel

To add menu items, create a superuser:

```
python manage.py createsuperuser
```

Then open:

```
http://127.0.0.1:8000/admin/
```

From admin panel, menu items can be added, edited, and deleted.

## Future Improvements

* Add cart system
* Add payment gateway
* Add login and register system
* Add food images from admin panel
* Add order history
* Deploy project online

## Author

Pranjal Dwivedi
