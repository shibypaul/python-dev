# Contact Diary

A web application where users register, log in and keep a personal diary of their contacts. It also lets them upload photos to a gallery. An admin can view and delete registered users.

Built with **Django** (Python), using SQLite as the database.

## Features

**Public pages**
- Home, About Us and Contact Us pages
- User registration (duplicate emails are rejected)
- Login (a logged-in user is redirected to the user home page)

**User module**
- View and edit profile
- Add, view, edit and delete contacts
- Search contacts by name
- Upload and view a photo gallery
- Change password
- Logout

**Admin module**
- Admin login
- View all registered users
- Delete users

## Tech stack

| Part | Technology |
|---|---|
| Backend | Django |
| Database | SQLite (`db.sqlite3`) |
| Frontend | HTML templates, CSS |
| Sessions | Django sessions |
| File uploads | Django `FileField` (`media/` folder) |

## Database models

| Model | Fields |
|---|---|
| `Register` | name, address, phone, email, password |
| `Contacts` | regid (link to Register), contactname, contactphone, contactemail |
| `gallery` | regid (link to Register), photo |

## Screenshots

### Public pages

| Home | Registration |
|---|---|
| ![Home](screenshots/01-home.png) | ![Registration](screenshots/02-registration.png) |

| About Us | Contact Us |
|---|---|
| ![About Us](screenshots/03-about-us.png) | ![Contact Us](screenshots/04-contact-us.png) |

![Login](screenshots/05-login.png)

### User module

| User home | Edit profile |
|---|---|
| ![User home](screenshots/06-user-home.png) | ![Edit profile](screenshots/07-edit-profile.png) |

| Add contact | View contacts |
|---|---|
| ![Add contact](screenshots/08-add-contact.png) | ![View contacts](screenshots/09-view-contacts.png) |

| Edit contact | Search contact |
|---|---|
| ![Edit contact](screenshots/10-edit-contact.png) | ![Search contact](screenshots/11-search-contact.png) |

| Upload gallery | View gallery |
|---|---|
| ![Upload gallery](screenshots/12-upload-gallery.png) | ![View gallery](screenshots/13-view-gallery.png) |

![Change password](screenshots/14-change-password.png)

### Admin module

| Admin login | Admin home |
|---|---|
| ![Admin login](screenshots/15-admin-login.png) | ![Admin home](screenshots/16-admin-home.png) |

![Admin: view users](screenshots/17-admin-view-users.png)

## How to run

1. Clone the repository
   ```
   git clone https://github.com/shibypaul/python-dev.git
   cd python-dev
   ```
2. (Optional) create a virtual environment
   ```
   python -m venv venv
   venv\Scripts\activate
   ```
3. Install the requirements
   ```
   python -m pip install -r requirements.txt
   ```
4. Create the database tables
   ```
   python manage.py makemigrations
   python manage.py migrate
   ```
5. Start the server
   ```
   python manage.py runserver
   ```
6. Open `http://127.0.0.1:8000/home/` in your browser.

## Project structure

```
python-dev/
├── manage.py
├── requirements.txt
├── DjangoNew_Project/      settings.py, urls.py
├── DjangoNew_App/          models.py, views.py, urls.py, templates
├── media/                  uploaded gallery photos (not in Git)
└── screenshots/            images used in this README
```

## Known limitations (planned improvements)

This is a learning project. Before using it for real data:

- Passwords are stored as plain text. Use Django's `make_password` / `check_password`, or Django's built-in `User` model.
- The admin account is identified by a hardcoded email and password. Use Django's `is_staff` or `is_superuser` flag instead.
- `SECRET_KEY` and `DEBUG = True` are development settings. Move the key to an environment variable and set `DEBUG = False` in production.
- Admin and user pages do not check login status on every view.

## Author

shibypaul
