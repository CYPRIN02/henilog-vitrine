# HENILOG — Site vitrine

Sources livrées par **AMADAGO IT** pour **HENILOG**. La version de travail présente les services, l’expérience avec NOVEA, les marques du Groupe STERNE, les zones desservies et les informations de l’entreprise. Le dépôt contient une application Flask et permet de générer un aperçu HTML autonome à partir des mêmes modèles.

## Démarrer sous Windows

Depuis le dossier du projet, avec Python 3.11 ou ultérieur.

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt -e .
Copy-Item .env.example .env
.\.venv\Scripts\python.exe run.py
```

Ouvrir [le site local](http://127.0.0.1:5000). Les demandes envoyées depuis Flask sont validées côté serveur et enregistrées dans `instance/henilog.db` avec cette configuration.

Sous Linux ou macOS, utiliser `python3 -m venv .venv`, copier le fichier avec `cp .env.example .env` et remplacer `.\.venv\Scripts\python.exe` par `.venv/bin/python`.

Le dossier `.venv` est recréé sur la machine qui exécute le projet à partir de `requirements.txt`. Il est exclu du dépôt et de l’archive client.

## Modifier le site

| Élément | Fichier ou dossier |
| --- | --- |
| Textes, navigation, services, zones et coordonnées | `src/henilog/data/site_content.json` |
| En-tête et pied de page | `src/henilog/templates/base.html` |
| Structure des sections | `src/henilog/templates/sections/` |
| Palette, typographie, mises en page et dimensions | `src/henilog/static/css/site.css` |
| Photos et polices embarquées | `src/henilog/static/images/` et `src/henilog/static/fonts/` |
| Logos du Groupe STERNE | `src/henilog/static/images/sterne/` |
| Libellés, choix et validation côté serveur du formulaire | `src/henilog/forms.py` |

Les textes JSON sont relus à chaque chargement Flask. Le fichier CSS commence par les variables de couleurs, typographie et espacements. Pour remplacer l’entrepôt et la carte, conserver les noms des photos ou modifier les deux chemins CSS. Le nom de la photo du camion est modifiable dans le JSON.

## Tester et générer l’aperçu client

Avec l’environnement Python du projet activé, exécuter les commandes suivantes.

```sh
python -m pytest
python export_preview.py
```

Ouvrir `dist/index.html` ou transmettre le dossier `dist` complet. Le formulaire de cet aperçu valide les champs dans le navigateur et affiche un message de démonstration. Les saisies ne sont ni envoyées ni enregistrées.

Sur GitHub, le workflow **Vérification et aperçu** lance les tests et publie l’archive téléchargeable `apercu-henilog` dans l’exécution Actions. Le contenu de `dist` est compatible avec un hébergement statique comme GitHub Pages. Le stockage des demandes nécessite l’application Flask.

## Déployer l’application Flask

Préparer `.env` à partir de `.env.example`. Générer la clé par `python -c "import secrets; print(secrets.token_hex(32))"` et renseigner `SECRET_KEY`.

- Avec Docker, exécuter `docker compose up --build -d`. Le volume `henilog_data` persiste les demandes et le service écoute sur le port 8000.
- Sur un serveur Linux sans Docker, définir `APP_ENV=production` dans `.env` et lancer `gunicorn --workers 1 --threads 4 --bind 127.0.0.1:8000 wsgi:app` derrière un proxy HTTPS.
- Utiliser `/health` comme point de contrôle HTTP. Persister et sauvegarder le répertoire SQLite en production.

La livraison affiche le bandeau de travail et demande aux moteurs de recherche de ne pas indexer la page. Avant ouverture du site officiel, prévoir la validation des textes et des coordonnées, le traitement des demandes et la politique de confidentialité. Le formulaire enregistre les demandes en base, sans notification par e-mail. Le champ `draft_notice` du JSON contrôle le bandeau et la directive d’indexation.

## Crédits des visuels

- [Entrepôt](https://images.unsplash.com/photo-1586528116311-ad8dd3c8310d), [camion](https://images.unsplash.com/photo-1616432043562-3671ea2e5242) et [carte](https://images.unsplash.com/photo-1524661135-423995f22d0b) utilisés dans la maquette.
- Polices [Manrope](https://fonts.google.com/specimen/Manrope) et [Oswald](https://fonts.google.com/specimen/Oswald) sous SIL Open Font License. Les licences sont incluses dans `src/henilog/static/fonts/`.
- Les logos du Groupe STERNE et de ses six marques illustrent le contexte de la collaboration avec NOVEA dans la maquette. Pour la mise en ligne officielle, valider leur utilisation avec leurs titulaires. [Présentation des marques du Groupe STERNE](https://www.groupe-sterne.com/fr/groupe-sterne-presentation/).
