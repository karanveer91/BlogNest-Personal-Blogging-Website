# BlogNest

A simple blog where you can sign up, log in, write posts, and read what others have shared.

Think of it as a small corner of the internet for your thoughts — no fuss, just stories.

## What you can do

- **Browse posts** on the home page
- **Create an account** and **log in** securely (passwords are stored hashed, not in plain text)
- **Write new blog posts** when you're signed in
- **Read full posts** on their own page
- **Log out** when you're done

## Tech stack

- **Python** with **Flask** for the backend
- **SQLite** for the database (a file called `blog.db` is created automatically)
- **HTML templates** (Jinja2) for the pages
- **Bootstrap 5** plus custom CSS for the look and feel

## Getting started

You'll need **Python 3** installed on your machine.

### 1. Clone or download this project

Open a terminal and go into the project folder:

```bash
cd "html&css project"
```

### 2. Set up a virtual environment (recommended)

```bash
python3 -m venv env
source env/bin/activate   # On Windows: env\Scripts\activate
```

### 3. Install dependencies

```bash
pip install Flask Flask-SQLAlchemy
```

### 4. Run the app

```bash
python app.py
```

Open your browser and visit:

**http://127.0.0.1:5000**

The database tables are created the first time you run the app — you don't need to set anything up manually.

## How to use it

1. Go to **Register** and create an account.
2. **Log in** with your username and password.
3. Click **Write** in the navigation bar to create a new post.
4. Fill in a title and description, then submit.
5. Your post appears on the home page. Anyone can read it; only logged-in users can write.

## Project structure

```
.
├── app.py              # Main Flask app, routes, and database models
├── blog.db             # SQLite database (created after first run)
├── static/
│   └── css/
│       └── style.css   # Custom styles
└── templates/
    ├── base.html       # Shared layout (nav, footer)
    ├── home.html       # Blog listing
    ├── login.html
    ├── register.html
    ├── create_blog.html
    └── blog_detail.html
```

## Routes at a glance

| URL            | What it does              |
|----------------|---------------------------|
| `/`            | Home — all blog posts     |
| `/register`    | Sign up                   |
| `/login`       | Log in                    |
| `/logout`      | Log out                   |
| `/create-blog` | Write a new post          |
| `/blog/<id>`   | Read a single post        |

## A few notes

- This is a learning project. The secret key in `app.py` is hardcoded — fine for local use, but you'd want to change that before putting it on the internet.
- You must be logged in to create a post. If you're not signed in and try to write, things may not work as expected.
- Debug mode is on when you run `app.py` directly, which is helpful while developing.

## License

Use it however you like for learning and practice.
