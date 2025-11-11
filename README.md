# Blog App

A simple Python MVC blog application built with Django. It allows creating blog posts with titles, short descriptions, colors, and thumbnails. Includes an admin panel for managing posts and an API for accessing data.

## Features

- Blog post listing page
- Admin panel for creating/editing posts
- REST API endpoint for blog data
- SQLite database (easily switchable to MySQL)

## Requirements

- Python 3.8+
- See requirements.txt for Python packages

## Installation

1. **Clone or Download the Repository**:
   - Download the project files to your local machine.

2. **Create a Virtual Environment**:
   ```
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install Dependencies**:
   ```
   pip install -r requirements.txt
   ```

4. **Navigate to the Project Directory**:
   ```
   cd blogapp  # The directory containing manage.py
   ```

5. **Run Migrations**:
   ```
   python manage.py migrate
   ```

6. **Create a Superuser** (for admin access):
   ```
   python manage.py createsuperuser
   ```
   - Follow the prompts to set username, email, and password.

## Running the App

1. **Start the Development Server**:
   ```
   python manage.py runserver
   ```

2. **Access the App**:
   - Blog Listing: http://127.0.0.1:8000/
   - Admin Panel: http://127.0.0.1:8000/admin/ (login with superuser credentials: admin/admin123)
   - API: http://127.0.0.1:8000/api/
3. make sure CORS setting are correctly added in .env file based on the port of the frontend server
## Database

- The app uses SQLite by default (`db.sqlite3`).
- To switch to MySQL:
  - Install MySQL and create a database.
  - Update `blogapp/settings.py`:
    ```python
    DATABASES = {
        'default': {
            'ENGINE': 'django.db.backends.mysql',
            'NAME': 'your_db_name',
            'USER': 'your_username',
            'PASSWORD': 'your_password',
            'HOST': 'localhost',
            'PORT': '3306',
        }
    }
    ```
  - Install PyMySQL: `pip install pymysql`
  - Add to `settings.py`:
    ```python
    import pymysql
    pymysql.install_as_MySQLdb()
    ```
  - Run migrations again.

## Usage

- **Admin Panel**: Add/edit blog posts with title, short description, post color (hex code), and thumbnail URL.
- **Blog Listing**: View all posts with thumbnails, descriptions, and colored titles.
- **API**: Get blog data in JSON format.

## Deployment

For production deployment:
- Set `DEBUG = False` in `settings.py`.
- Configure `ALLOWED_HOSTS`.
- Use a WSGI server like Gunicorn.
- Run `python manage.py collectstatic` for static files.

## Contributing

Feel free to fork and contribute!

## License

This project is open-source. Use at your own risk.
