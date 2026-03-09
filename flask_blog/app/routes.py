import os
import secrets
from PIL import Image
from flask import render_template, url_for, flash, redirect, request, abort
from app import app, db
from app.forms import RegistrationForm, LoginForm, PostForm, UpdateAccountForm, BlogCreationForm, JoinBlogForm
from app.models import User, Post, Blog
from flask_login import login_user, current_user, logout_user, login_required
from werkzeug.security import generate_password_hash, check_password_hash
from werkzeug.utils import secure_filename
from datetime import timedelta  # Added for setting the remember duration



def save_picture(form_picture):
    random_hex = secrets.token_hex(8)
    _, f_ext = os.path.splitext(form_picture.filename)
    picture_fn = random_hex + f_ext
    picture_path = os.path.join(app.root_path, 'static/uploads', picture_fn)

    output_size = (250, 250)
    i = Image.open(form_picture)
    i.thumbnail(output_size)
    i.save(picture_path)

    return picture_fn


@app.route("/")
@app.route("/welcome")
def welcome():
    return render_template('welcome.html', title='Welcome')

@app.route("/home")
@login_required
def home():
    if current_user.blogs:
        posts = Post.query.order_by(Post.date_posted.desc()).all()  # Order posts by date_posted in descending order
        return render_template('home.html', posts=posts)
    else:
        return redirect(url_for('choose_blog'))

@app.route("/register", methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('home'))
    form = RegistrationForm()
    if form.validate_on_submit():
        hashed_password = generate_password_hash(form.password.data)
        user = User(username=form.username.data, email=form.email.data, password_hash=hashed_password)
        db.session.add(user)
        db.session.commit()
        flash('Your account has been created!', 'success')
        login_user(user)
        return redirect(url_for('choose_blog'))
    return render_template('register.html', title='Register', form=form)

@app.route("/login", methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('home'))
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(email=form.email.data).first()
        if user and user.verify_password(form.password.data):
            login_user(user, remember=form.remember.data, duration=timedelta(minutes=30))
            next_page = request.args.get('next')
            if not user.blogs:
                return redirect(url_for('choose_blog'))
            return redirect(next_page) if next_page else redirect(url_for('home'))
        else:
            flash('Login Unsuccessful. Please check email and password', 'danger')
    return render_template('login.html', title='Login', form=form)

@app.route("/choose_blog")
@login_required
def choose_blog():
    return render_template('choose_blog.html', title='Choose Blog')

@app.route("/create_blog", methods=['GET', 'POST'])
@login_required
def create_blog():
    form = BlogCreationForm()
    if form.validate_on_submit():
        blog = Blog(title=form.title.data)
        db.session.add(blog)
        db.session.commit()
        current_user.blogs.append(blog)
        db.session.commit()
        flash('Your blog has been created!', 'success')
        return redirect(url_for('dashboard', blog_id=blog.id))  # Include blog_id
    return render_template('create_blog.html', title='Create Blog', form=form)

@app.route("/join_blog", methods=['GET', 'POST'])
@login_required
def join_blog():
    form = JoinBlogForm()
    if form.validate_on_submit():
        blog = Blog.query.get(form.blog_id.data)
        if blog:
            current_user.blogs.append(blog)
            db.session.commit()
            flash('You have joined the blog!', 'success')
            return redirect(url_for('dashboard', blog_id=blog.id))  # Include blog_id
        else:
            flash('No blog with that ID exists. Please create a new blog.', 'danger')
            return redirect(url_for('choose_blog'))
    return render_template('join_blog.html', title='Join Blog', form=form)

@app.route("/logout")
def logout():
    logout_user()
    return redirect(url_for('home'))

@app.route("/dashboard/<int:blog_id>")
@login_required
def dashboard(blog_id):
    blog = Blog.query.get_or_404(blog_id)
    if current_user not in blog.users:
        abort(403)
    posts = Post.query.filter_by(blog_id=blog_id).order_by(Post.date_posted.desc()).all()  # Order posts by date_posted in descending order
    form = PostForm()
    return render_template('dashboard.html', blog=blog, posts=posts, form=form)

@app.route("/post/new/<int:blog_id>", methods=['GET', 'POST'])
@login_required
def new_post(blog_id):
    blog = Blog.query.get_or_404(blog_id)
    if current_user not in blog.users:
        return redirect(url_for('choose_blog'))
    form = PostForm()
    if form.validate_on_submit():
        if form.image.data:
            picture_file = save_picture(form.image.data)
            post = Post(title=form.title.data, content=form.content.data, image_file=picture_file, author=current_user, blog=blog)
        else:
            post = Post(title=form.title.data, content=form.content.data, author=current_user, blog=blog)
        db.session.add(post)
        db.session.commit()
        flash('Your post has been created!', 'success')
        return redirect(url_for('dashboard', blog_id=blog.id))
    return render_template('create_post.html', title='New Post', form=form)


@app.route("/post/<int:post_id>/delete", methods=['POST'])
@login_required
def delete_post(post_id):
    post = Post.query.get_or_404(post_id)
    blog = post.blog
    if post.author != current_user and current_user not in blog.users:
        abort(403)
    db.session.delete(post)
    db.session.commit()
    flash('Your post has been deleted!', 'success')
    return redirect(url_for('dashboard', blog_id=blog.id))


@app.route("/account", methods=['GET', 'POST'])
@login_required
def account():
    form = UpdateAccountForm()
    if form.validate_on_submit():
        if form.picture.data:
            picture_file = save_picture(form.picture.data)
            current_user.image_file = picture_file
        current_user.username = form.username.data
        current_user.email = form.email.data
        db.session.commit()
        flash('Your account has been updated!', 'success')
        return redirect(url_for('account'))
    elif request.method == 'GET':
        form.username.data = current_user.username
        form.email.data = current_user.email
    image_file = url_for('static', filename='uploads/' + current_user.image_file)
    return render_template('account.html', title='Account', image_file=image_file, form=form)

