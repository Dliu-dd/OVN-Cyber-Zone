import datetime
import os
import secrets
import io
import base64
import zoneinfo
import json

import bcrypt
import pyotp
import qrcode
from flask import Flask, session, redirect, request, render_template
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import String, DateTime


app = Flask(__name__)
app.secret_key = os.getenv('SECRET_KEY', secrets.token_hex(32))

DB_USER = os.getenv('MYSQL_USER', 'user')
DB_PASSWD = os.getenv('MYSQL_PASSWD', 'user')
DB_HOST = os.getenv('DB_HOST', 'localhost')
DB_PORT = os.getenv('DB_PORT', 3306)
DB_NAME = os.getenv('DB_NAME', 'database')
DB_URI = f'mysql+pymysql://{DB_USER}:{DB_PASSWD}@{DB_HOST}:{DB_PORT}/{DB_NAME}'
ADMIN_PASSWORD = os.getenv('ADMIN_PASSWORD', 'adminadmin')

app.config['SQLALCHEMY_DATABASE_URI'] = DB_URI
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SQLALCHEMY_ECHO'] = False

class Base(DeclarativeBase):
    pass

db = SQLAlchemy(model_class=Base)
db.init_app(app)


class User(db.Model):
    __tablename__ = 'users'

    id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str] = mapped_column(String(32), unique=True)
    password: Mapped[str] = mapped_column(String(60))

    start_work: Mapped[datetime.datetime | None] = mapped_column(DateTime, nullable=True, default=None)
    work_time: Mapped[int] = mapped_column(default=0)

    otp_secret: Mapped[str | None] = mapped_column(String(32), default=None)


def hash_password(password: str):
    return bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()


def verify_password(password: str, hpassword: str):
    return bcrypt.checkpw(password.encode(), hpassword.encode())


def verify(username: str, password: str):
    user = db.session.execute(db.select(User).where(User.username == username)).scalar()
    if user is None:
        return False
    return verify_password(password, user.password)


with app.app_context():
    db.create_all()
    res = db.session.execute(db.select(User).where(User.username == 'admin')).scalar()
    if res is None:
        db.session.add(User(username='admin', password=hash_password(ADMIN_PASSWORD)))
        db.session.commit()


@app.get('/')
def dashbaord():
    if not 'user' in session:
        return redirect('/login/')
    if not 'verify' in session:
        return redirect('/verify-otp/')
    user = db.session.execute(db.select(User).where(User.username == session['user'])).scalar()
    if user.start_work is not None:
        user.start_work = user.start_work.astimezone(zoneinfo.ZoneInfo('Asia/Taipei'))
    return render_template('index.html', user=user)


@app.get('/admin/')
def admin():
    if not 'user' in session:
        return redirect('/login/')
    if not 'verify' in session:
        return redirect('/verify-otp/')
    if session['user'] != 'admin':
        return redirect('/')
    users = db.session.execute(db.select(User)).scalars().all()
    return render_template('admin.html', users=users)


@app.get('/admin/<int:user_id>/clean/')
def clean_work_time(user_id: int):
    if not 'user' in session:
        return redirect('/login/')
    if not 'verify' in session:
        return redirect('/verify-otp/')
    if session['user'] != 'admin':
        return redirect('/')
    user = db.session.execute(db.select(User).where(User.id == user_id)).scalar()
    if user is None:
        return redirect('/admin/')
    user.work_time = 0
    db.session.commit()
    return redirect('/admin/')


@app.get('/trigger-working/')
def trigger_working():
    if not 'user' in session:
        return redirect('/login/')
    if not 'verify' in session:
        return redirect('/verify-otp/')
    user = db.session.execute(db.select(User).where(User.username == session['user'])).scalar()
    if user.start_work is None:
        user.start_work = datetime.datetime.now()
    else:
        user.work_time += (datetime.datetime.now() - user.start_work).total_seconds()
        user.start_work = None
    db.session.commit()
    return redirect('/')


@app.route('/login/', methods=['GET', 'POST'])
def login():
    if 'user' in session:
        return redirect('/')
    if request.method == 'GET':
        return render_template('login.html')
    if (not request.form.get('username')) or (not request.form.get('password')):
        return render_template('login.html')
    username, password = request.form.get('username'), request.form.get('password')
    if verify(username, password):
        session['user'] = username
        return redirect('/setup-otp/')
    return render_template('login.html')


@app.route('/register/', methods=['GET', 'POST'])
def register():
    if 'user' in session:
        return redirect('/')
    if request.method == 'GET':
        return render_template('register.html')
    if (not request.form.get('username')) or (not request.form.get('password')) or (not request.form.get('password-confirm')):
        return render_template('register.html')
    username, password, password_confirm = request.form.get('username'), request.form.get('password'), request.form.get('password-confirm')
    if password != password_confirm:
        return render_template('register.html')
    res = db.session.execute(db.select(User).where(User.username == username)).scalar()
    if res is not None:
        return render_template('register.html')
    db.session.add(User(username=username, password=hash_password(password)))
    db.session.commit()
    session['user'] = username
    return redirect('/setup-otp/')


@app.get('/setup-otp/')
def setup_otp():
    if 'user' not in session:
        return redirect('/login/')
    user = db.session.execute(db.select(User).where(User.username == session['user'])).scalar()
    if user.otp_secret is not None:
        return redirect('/verify-otp/')
    otp_secret = pyotp.random_base32()
    user.otp_secret = otp_secret
    db.session.commit()
    totp = pyotp.TOTP(otp_secret)
    uri = totp.provisioning_uri(name=user.username, issuer_name='Project Company Auth')
    img = qrcode.make(uri)
    buf = io.BytesIO()
    img.save(buf, format='PNG')
    b64_qrcode = base64.b64encode(buf.getvalue()).decode()
    return render_template('setup-otp.html', b64_qrcode=b64_qrcode)


@app.route('/verify-otp/', methods=['GET', 'POST'])
def verify_otp():
    if 'user' not in session:
        return redirect('/login/')
    if 'verify' in session:
        return redirect('/')
    if request.method == 'GET':
        return render_template('verify-otp.html')
    if not request.form.get('otp'):
        return render_template('verify-otp.html')
    otp = request.form.get('otp')
    user = db.session.execute(db.select(User).where(User.username == session['user'])).scalar()
    totp = pyotp.TOTP(user.otp_secret)
    ts = datetime.datetime.now(zoneinfo.ZoneInfo('Asia/Taipei')).strftime('%Y:%m:%d %H:%M:%S')
    if totp.verify(otp):
        session['verify'] = True
        print(f'[OTP] {json.dumps({"user": session["user"], "ip": request.remote_addr, "port": request.environ.get("REMOTE_PORT"), "status": "Success", "ts": ts})}', flush=True)
        return redirect('/')
    else:
        print(f'[OTP] {json.dumps({"user": session["user"], "ip": request.remote_addr, "port": request.environ.get("REMOTE_PORT"), "status": "Failed", "ts": ts})}', flush=True)
    return render_template('verify-otp.html')


@app.get('/logout/')
def logout():
    session.pop('user', None)
    session.pop('verify', None)
    return redirect('/login/')
