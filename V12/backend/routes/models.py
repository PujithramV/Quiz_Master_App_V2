from routes.database import db
from flask_security import UserMixin, RoleMixin
import uuid
from datetime import datetime

# Association table for roles and users
roles_users = db.Table(
    'roles_users',
    db.Column('user_id', db.Integer(), db.ForeignKey('user.id')),
    db.Column('role_id', db.Integer(), db.ForeignKey('role.id'))
)

class Role(db.Model, RoleMixin):
    id = db.Column(db.Integer(), primary_key=True)
    name = db.Column(db.String(80), unique=True)
    description = db.Column(db.String(255))

class User(db.Model, UserMixin):
    __tablename__ = 'user'
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    email = db.Column(db.String(255), unique=True, nullable=False)
    password = db.Column(db.String(255), nullable=False)
    active = db.Column(db.Boolean(), default=True)
    
    full_name = db.Column(db.String, nullable=False)
    stream = db.Column(db.String, nullable=False)
    DOB = db.Column(db.String, nullable=False)
    # Flask Security
    fs_uniquifier = db.Column(db.String(64), unique=True, nullable=False, default=lambda: str(uuid.uuid4()))
    roles = db.relationship('Role', secondary=roles_users, backref=db.backref('users', lazy='dynamic'))

    # Relationship to subjects via association table
    subjects = db.relationship('Subject', secondary='user_subject', backref='users', lazy='dynamic')
    scores = db.relationship('Scores', backref='user', lazy=True)

class Subject(db.Model):
    __tablename__ = 'subject'
    sub_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    sub_name = db.Column(db.String, nullable=False)
    sub_about = db.Column(db.String, nullable=False)
    chapters = db.relationship('Chapter', backref='subject', lazy=True)
    # users: backref from User_Subject

class User_Subject(db.Model):
    __tablename__ = 'user_subject'
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), primary_key=True)
    subject_id = db.Column(db.Integer, db.ForeignKey('subject.sub_id'), primary_key=True)
    # Composite primary key (user_id, subject_id)

class Chapter(db.Model):
    __tablename__ = 'chapter'
    chap_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    subject_id = db.Column(db.Integer, db.ForeignKey('subject.sub_id'), nullable=False)
    chap_name = db.Column(db.String, nullable=False)
    chap_about = db.Column(db.String, nullable=False)
    quizzes = db.relationship('Quiz', backref='chapter', lazy=True)

class Quiz(db.Model):
    __tablename__ = 'quiz'
    qz_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    ch_id = db.Column(db.Integer, db.ForeignKey('chapter.chap_id'), nullable=False)
    qz_name = db.Column(db.String, nullable=False)
    date = db.Column(db.String, nullable=False)
    start_time = db.Column(db.DateTime, nullable=False)
    end_time = db.Column(db.DateTime, nullable=False)
    time_dur = db.Column(db.String, nullable=False)
    questions = db.relationship('Questions', backref='quiz', lazy=True)
    scores = db.relationship('Scores', backref='quiz', lazy=True)

class Questions(db.Model):
    __tablename__ = 'questions'
    ques_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    quiz_id = db.Column(db.Integer, db.ForeignKey('quiz.qz_id'), nullable=False)
    ques_stat = db.Column(db.String, nullable=False)
    opt_1 = db.Column(db.String, nullable=False)
    opt_2 = db.Column(db.String, nullable=False)
    opt_3 = db.Column(db.String, nullable=False)
    opt_4 = db.Column(db.String, nullable=False)
    opt_c = db.Column(db.String, nullable=False)  # correct option

class Scores(db.Model):
    __tablename__ = 'scores'
    sc_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    quiz_id = db.Column(db.Integer, db.ForeignKey('quiz.qz_id'), nullable=False)
    uu_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    time_atmpt = db.Column(db.String, nullable=False)
    total_sc = db.Column(db.Integer, nullable=False)
    # user: backref from User
    # quiz: backref from Quiz