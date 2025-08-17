from flask import Blueprint, render_template, url_for, request, flash, redirect, jsonify
from flask_login import login_user, login_required, logout_user, current_user
from .models import User, Note
from . import db
import json

# set blueprint
views = Blueprint("views", __name__)


# default/home route
@views.route("/", methods=['GET', 'POST'])
@views.route("/home", methods=['GET', 'POST'])
@views.route("/index", methods=['GET', 'POST'])
def home():
    if request.method == 'POST':
        if not current_user.is_authenticated:
            flash('You need to log in to comment!', category='error')
            return redirect(url_for('views.login'))

        note = request.form.get('note')
        if not note:
            flash('Comment field cannot be empty!', category='error')
        else:
            new_note = Note(data=note, user_id=current_user.id)
            db.session.add(new_note)
            db.session.commit()
            flash('Comment Added!', category='success')
        return redirect(url_for('views.home'))

    return render_template("home.html", user=current_user)

# gallery route
@views.route("/Games")
@login_required
def games():
    return render_template("games.html", user=current_user)

# contact route
@views.route("/Login", methods=['POST', 'GET'])
@login_required
def login():
    if request.method =='POST':
        note = request.form.get('note')
        if len(note) < 1:
            flash('Comment field cannot be empty!')
        else:
            new_note = Note(data=note, user_id=current_user.id)
            db.session.add(new_note)
            db.session.commit()
            flash("Comment Added!", category='success')
    
    return render_template("login.html", user=current_user)



#delete note route
@views.route("/delete-note", methods=['POST'])
def delete_note():
    note = json.loads(request.data)
    noteId = note['noteId']
    note = Note.query.get(noteId)
    if note:
        if note.user_id == current_user.id:
            db.session.delete(note)
            db.session.commit()

    return jsonify({})

@views.route("/sign_up", methods=['GET', 'POST'])
def sign_up():
    if request.method == 'POST':
        # handle the form submission here
        email = request.form.get('email')
        password = request.form.get('password')
        # create user, add to db, flash success, etc.
        return redirect(url_for('views.login'))
    return render_template("sign_up.html", user=current_user)

# add this to your views.py or auth.py
@views.route("/logout")
@login_required
def logout():
    logout_user()  # ends the user session
    flash("You have been logged out.", category="success")
    return redirect(url_for("views.login"))



