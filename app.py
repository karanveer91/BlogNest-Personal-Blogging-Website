from flask import Flask, render_template, request, redirect, session, flash
from flask_sqlalchemy import  SQLAlchemy
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash 

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///blog.db'
app.config['SECRET_KEY']= 'VANSHH'
# db.SQLAlchemy(app)

db = SQLAlchemy(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(200),unique = True , nullable = False)
    password = db.Column(db.String(150) , nullable = False)


class Blog(db.Model):
    id = db.Column(db.Integer, primary_key = True)
    title = db.Column(db.String(100), nullable = False)
    description = db.Column(db.Text, nullable = False)
    create_at = db.Column(db.DateTime, default = datetime.utcnow)
    author = db.Column(db.String(250), nullable = False)


with app.app_context():
    db.create_all()

# with app.context():
#     db.create_all()


@app.route("/")
def home():
    all_blog = Blog.query.all()
    return render_template("home.html", all_blog = all_blog)

@app.route("/register" , methods = ["POST", "GET"])
def register():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")
        new_password = generate_password_hash(password = password) #this line generate password in hash value
        print(username , password)
        user = User.query.filter_by(username = username).first()
        if not user:
            new_user = User(username = username, password = new_password)
            db.session.add(new_user)
            db.session.commit()
            return redirect("/login")
    return render_template("register.html")

#provide a user login page to connect the login
@app.route("/login" , methods = ["POST" , "GET"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")
        user = User.query.filter_by(username = username).first()
        if user and check_password_hash(user.password , password):
            session["user"] = username
            flash("Login Successful", "Success")
            return redirect("/")

    return render_template("login.html")

@app.route("/logout", methods = ["POST" , "GET"]) #, methods = ["POST" , "GET"]
def logout():
    session.pop("user")
    flash("Logout Successful", "Success")
    return redirect("/login")

@app.route("/create-blog", methods = ["post","GET"])
def create_blog():
    if request.method == "POST":
        title = request.form.get("title")
        description = request.form.get("description")
        new_blog = Blog(title = title, description = description, author = session["user"])
        db.session.add(new_blog)
        db.session.commit()
        return redirect(f"/blog/{new_blog.id}")

    return render_template("create_blog.html")

@app.route("/blog/<int:blog_id>")
def read_blog(blog_id):
    blog = Blog.query.get_or_404(blog_id)
    return render_template("blog_detail.html", blog=blog)




# @app.route("/about")
# def about():
#     return "hello this is the about page"

if __name__ == "__main__":
    app.run(debug=True)

    