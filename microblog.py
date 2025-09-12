import sqlalchemy as sa
import sqlalchemy.orm as so
from app import app, db
from app.models import User, Post, followers


@app.shell_context_processor
def make_shell_context():
    print('shell context processor is called')
    return {'sa': sa, 'so': so, 'db': db, 'User': User, 'Post': Post}