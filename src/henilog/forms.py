from flask_wtf import FlaskForm
from wtforms import SelectField, StringField, SubmitField, TextAreaField
from wtforms.fields import SelectChoice
from wtforms.validators import DataRequired, Email, Length


class ContactForm(FlaskForm):
    company = StringField(
        "Nom / entreprise",
        validators=[
            DataRequired(message="Indiquez votre nom ou celui de votre entreprise."),
            Length(max=150, message="Utilisez 150 caractères maximum."),
        ],
    )
    phone = StringField(
        "Téléphone",
        validators=[
            DataRequired(message="Indiquez votre numéro de téléphone."),
            Length(max=40, message="Utilisez 40 caractères maximum."),
        ],
    )
    email = StringField(
        "E-mail",
        validators=[
            DataRequired(message="Indiquez votre adresse e-mail."),
            Email(message="Saisissez une adresse e-mail valide."),
            Length(max=255, message="Utilisez 255 caractères maximum."),
        ],
    )
    need_type = SelectField(
        "Type de besoin",
        choices=[
            SelectChoice("tournee", "Tournée régulière"),
            SelectChoice("renfort", "Renfort ponctuel"),
            SelectChoice("sous-traitance", "Sous-traitance transport"),
            SelectChoice("autre", "Autre demande"),
        ],
    )
    message = TextAreaField(
        "Détails de la mission",
        validators=[
            DataRequired(message="Décrivez la mission."),
            Length(min=10, max=3000, message="Utilisez entre 10 et 3 000 caractères."),
        ],
    )
    submit = SubmitField("Envoyer la demande")
