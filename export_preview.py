"""Génère un aperçu HTML autonome avec les mêmes modèles que Flask."""

from pathlib import Path
from shutil import copytree

from flask import render_template

from henilog import create_app
from henilog.content import load_site_content
from henilog.forms import ContactForm


def export_preview(output: Path) -> None:
    app = create_app("testing")
    with app.test_request_context():
        page = render_template(
            "index.html",
            site=load_site_content(),
            form=ContactForm(),
            asset_url=lambda filename: f"assets/{filename}",
            contact_action="#contact",
            preview=True,
        )

    output.mkdir(parents=True, exist_ok=True)
    copytree(app.static_folder, output / "assets", dirs_exist_ok=True)
    (output / "index.html").write_text(page, encoding="utf-8")


if __name__ == "__main__":
    export_preview(Path("dist"))
    print("Aperçu disponible dans dist/index.html.")
