# BlogNest

A simple blog where you can sign up, log in, write posts, and read what others have shared.

Think of it as a small corner of the internet for your thoughts — no fuss, just stories. The site is built with **accessibility in mind**, so blind and low-vision users can read content, fill in forms, and listen to pages with screen readers and text-to-speech.

## What you can do

- **Browse posts** on the home page
- **Create an account** and **log in** securely (passwords are stored hashed, not in plain text)
- **Write new blog posts** when you're signed in
- **Edit and delete your own posts**
- **Read full posts** on their own page
- **Listen to page content** with built-in text-to-speech controls
- **Log out** when you're done

## Accessibility features

BlogNest is designed to work well with assistive technology:

### Screen reader support

- **Semantic HTML** — pages use landmarks such as `header`, `nav`, `main`, `article`, and `footer`
- **Skip link** — press Tab on any page to jump straight to the main content
- **Descriptive labels** — buttons and links explain what they do (for example, “Read full post: My Story”)
- **Form labels** — every input has a visible label linked with `for` / `id`
- **Live announcements** — success and error messages use `aria-live` so screen readers announce them
- **Heading structure** — pages use a clear heading order (`h1`, `h2`, `h3`)
- **Dates** — publish dates use the `<time>` element with a machine-readable format
- **Keyboard focus** — visible focus rings on links, buttons, and form fields

### Text-to-speech (listen aloud)

Near the top of every page you will find:

- **Listen to this page** — reads the main content aloud using your browser’s speech engine
- **Stop** — stops reading immediately
- **Escape key** — also stops reading while text-to-speech is active

On the home page, each post card can be read. On a single post page, the full article is read.

### Writing and editing posts

- Title and content fields are fully keyboard accessible
- Required fields are marked and announced to assistive technology
- Help text explains what to enter in longer fields
- Login and register forms support standard browser autofill (`username`, `password`)

### Recommended assistive tools

You can use BlogNest with any modern screen reader, for example:

- **NVDA** or **JAWS** on Windows
- **VoiceOver** on macOS and iOS (Safari)
- **TalkBack** on Android (Chrome)

For the best experience, use an up-to-date browser such as Chrome, Firefox, Safari, or Edge.

## Tech stack

- **Python** with **Flask** for the backend
- **SQLite** for the database (a file called `blog.db` is created automatically)
- **HTML templates** (Jinja2) for the pages
- **Bootstrap 5** plus custom CSS for the look and feel
- **Vanilla JavaScript** for text-to-speech controls (Web Speech API)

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
5. Your post appears on the home page. Anyone can read it; only logged-in users can write, edit, or delete their own posts.
6. Use **Listen to this page** if you want the browser to read content aloud.

## Project structure

```
.
├── app.py              # Main Flask app, routes, and database models
├── blog.db             # SQLite database (created after first run)
├── static/
│   ├── css/
│   │   └── style.css   # Custom styles (includes accessibility styles)
│   └── js/
│       └── accessibility.js  # Text-to-speech controls
└── templates/
    ├── base.html       # Shared layout (nav, skip link, TTS toolbar)
    ├── home.html       # Blog listing
    ├── login.html
    ├── register.html
    ├── create_blog.html
    ├── edit_blog.html
    └── blog_detail.html
```

## Routes at a glance

| URL                    | What it does                    |
|------------------------|---------------------------------|
| `/`                    | Home — all blog posts           |
| `/register`            | Sign up                         |
| `/login`               | Log in                          |
| `/logout`              | Log out                         |
| `/create-blog`         | Write a new post                |
| `/blog/<id>`           | Read a single post              |
| `/blog/<id>/edit`      | Edit your own post              |
| `/blog/<id>/delete`    | Delete your own post (POST)     |

## Accessibility testing tips

1. **Keyboard only** — Tab through the page and confirm you can reach every link, button, and form field.
2. **Skip link** — Press Tab once on page load and activate “Skip to main content”.
3. **Screen reader** — Turn on VoiceOver, NVDA, or another reader and browse home, a post, and the write form.
4. **Text-to-speech** — Click “Listen to this page” and confirm the main content is read aloud; press Stop or Escape to cancel.
5. **Forms** — Confirm each field is announced with its label when you focus it.

## A few notes

- This is a learning project. The secret key in `app.py` is hardcoded — fine for local use, but you'd want to change that before putting it on the internet.
- You must be logged in to create, edit, or delete a post.
- Text-to-speech depends on your browser and operating system voices. If “Listen to this page” does not work, try a different browser.
- Debug mode is on when you run `app.py` directly, which is helpful while developing.

## License

Use it however you like for learning and practice.
