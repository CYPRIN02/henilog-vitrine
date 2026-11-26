from henilog import create_app
from henilog.extensions import db
from henilog.models import ContactRequest


def test_home_and_health():
    app = create_app("testing")
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 200
    page = response.get_data(as_text=True)
    assert all(f'id="{section}"' in page for section in (
        "accueil", "services", "experience", "groupe-sterne", "zones", "entreprise", "contact"
    ))
    assert client.get("/static/images/entrepot.jpg").status_code == 200
    assert client.get("/health").get_json()["status"] == "ok"


def test_sterne_logos_are_embedded_and_served():
    client = create_app("testing").test_client()
    page = client.get("/").get_data(as_text=True)
    for file in (
        "groupe-sterne.png", "sterne-regular.png", "sterne-express.png",
        "sterne-time-critical.png", "sterne-care.png", "sterne-city.png", "nox.png",
    ):
        path = f"/static/images/sterne/{file}"
        assert f'src="{path}"' in page
        logo = client.get(path)
        assert logo.status_code == 200
        assert logo.mimetype == "image/png"


def test_contact_request_is_saved():
    app = create_app("testing")
    client = app.test_client()
    response = client.post(
        "/",
        data={
            "company": "Entreprise test",
            "phone": "0600000000",
            "email": "test@example.com",
            "need_type": "tournee",
            "message": "Besoin d'une tournée régulière dans les Yvelines.",
        },
        follow_redirects=True,
    )
    assert response.status_code == 200
    assert "Votre demande a bien été enregistrée." in response.get_data(as_text=True)
    with app.app_context():
        assert db.session.query(ContactRequest).count() == 1


def test_contact_errors_are_attached_to_fields():
    app = create_app("testing")
    response = app.test_client().post("/", data={"email": "invalide"})
    assert 'aria-describedby="email-error"' in response.get_data(as_text=True)
    with app.app_context():
        assert db.session.query(ContactRequest).count() == 0


def test_contact_rejects_requests_without_csrf_token():
    app = create_app("testing", {"WTF_CSRF_ENABLED": True})
    client = app.test_client()
    assert 'name="csrf_token"' in client.get("/").get_data(as_text=True)
    assert client.post("/").status_code == 400
