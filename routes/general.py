
from flask import Blueprint, render_template, redirect, url_for, flash, request



general_bp = Blueprint("/", __name__)



@general_bp.route("/")
def landing_page():
    return render_template("landing_page.html", current_user=None)


