from flask import Blueprint, flash, jsonify, redirect, render_template, url_for

from .content import load_site_content
from .extensions import db
from .forms import ContactForm
from .models import ContactRequest


main = Blueprint("main", __name__)


@main.get("/health")
def health():
    return jsonify(status="ok", service="henilog-vitrine")


@main.route("/", methods=["GET", "POST"])
def home():
    form = ContactForm()
    if form.validate_on_submit():
        request = ContactRequest(
            company=form.company.data.strip(),
            phone=form.phone.data.strip(),
            email=form.email.data.lower().strip(),
            need_type=form.need_type.data,
            message=form.message.data.strip(),
        )
        db.session.add(request)
        db.session.commit()
        flash("Votre demande a bien été enregistrée.", "success")
        return redirect(url_for("main.home", _anchor="contact"))

    return render_template(
        "index.html",
        site=load_site_content(),
        form=form,
        asset_url=lambda filename: url_for("static", filename=filename),
        contact_action=url_for("main.home", _anchor="contact"),
        preview=False,
    )
