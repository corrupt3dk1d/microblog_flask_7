from flask_login import current_user, login_user, logout_user, login_required
from app import app, db
from flask import render_template, flash, redirect, url_for, request
from urllib.parse import urlsplit
from app.forms import LoginForm, RegistrationForm, EditProfileForm
from app.models import User, Post
import sqlalchemy as sa
from datetime import datetime, timezone

@app.route('/')
@app.route('/index')
@login_required
def index():
  posts = db.session.scalars(sa.select(Post)).all()
  return render_template('index.html', title='Home', posts=posts)

@app.route('/login', methods=['GET', 'POST'])
def login():
  if current_user.is_authenticated:
    return redirect(url_for('index'))
  form = LoginForm()
  if form.validate_on_submit():
    user = db.session.scalar(
    sa.select(User).where(User.username == form.username.data))
    if user is None:
      flash('Invalid username')
      return redirect(url_for('login'))
    if not user.check_password(form.password.data):
      flash(f'Password is incorrect')
      flash(f'Idiot. Password for user {user.username} is {user.password_hash}')
      return redirect(url_for('login'))
    login_user(user, remember=form.remember_me.data)
    next_page = request.args.get('next')
    if not next_page or urlsplit(next_page).netloc != '':
      next_page = url_for('index')
    return redirect(next_page)

  return render_template('login.html', title='Sign In', form=form)

@app.route('/logout')
def logout():
  logout_user()
  return redirect(url_for('index'))

@app.route('/register', methods=['GET', 'POST'])
def register():
  if current_user.is_authenticated:
    return redirect(url_for('index'))
  form = RegistrationForm()
  if form.validate_on_submit():
    user = User(username=form.username.data, email=form.email.data)
    user.set_password(form.password.data)
    db.session.add(user)
    db.session.commit()
    flash('Congratulation, you are registred.')
    return redirect(url_for('login'))
  return render_template('register.html', title='Register', form=form)


@app.route('/user/<username>')
@login_required
def user(username):
  user = db.first_or_404(sa.select(User).where(User.username == username))
  posts = []
  post_query = db.session.query(Post)
  if post_query.count():
    ## posts = db.session.scalars(post_query.filter(Post.author.username == username)).all()  Ошибка, т.к автора и юзернейма нету у NoneType
    posts = post_query.where(Post.author.username == username).all()
  return render_template('user.html', user=user, posts=posts)


@app.before_request
def before_request():
  if current_user.is_authenticated:
    current_user.last_seen = datetime.now(timezone.utc)
    db.session.commit()


@app.route('/edit_profile', methods=['GET', 'POST'])
def edit_profile():
  form = EditProfileForm(current_user.username)
  if form.validate_on_submit():
    current_user.username = form.username.data
    current_user.about_me = form.about_me.data
    db.session.commit()
    flash('Your changes have been saved.')
    return redirect(url_for('edit_profile'))
  elif request.method == 'GET':
    form.username.data = current_user.username
    form.about_me.data = current_user.about_me
  return render_template('edit_profile.html', form=form)