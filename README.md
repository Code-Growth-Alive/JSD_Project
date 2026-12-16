# JSD Grands Lacs — Website (monorepo snapshot)

Website of **JSD Grands Lacs**, a non-profit organisation: a Django site with an administration back-office (`Backend/`) and a small Node.js newsletter service (`Server/`).

> **Note:** active development continues in the separate repositories [JSD_Backend](https://github.com/Code-Growth-Alive/JSD_Backend) (Django site) and [JSD_Server](https://github.com/Code-Growth-Alive/JSD_Server) (newsletter API). This repository is an earlier combined snapshot.

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-5.0-092E20?logo=django&logoColor=white)
![Node.js](https://img.shields.io/badge/Node.js-339933?logo=nodedotjs&logoColor=white)
![Express](https://img.shields.io/badge/Express-4-000000?logo=express&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-4479A1?logo=mysql&logoColor=white)
![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)

## Features

- **Public site** — articles with categories, likes and comments; projects; job offers, calls for tenders and online applications; team and testimonials; donations.
- **Back-office** — manage articles (Summernote editor), projects, funders, job offers and applications, volunteers, donations, testimonials and users.
- **Newsletter service** — subscribe, send newsletters by email, unsubscribe with confirmation.

## Repository layout

| Path | Content |
|---|---|
| `Backend/` | Django project: apps `client`, `dashboard`, `recrutement`, `user`, `donation`; `passenger_wsgi.py` for Passenger hosting |
| `Server/` | Express + MySQL newsletter service (`app.js`, `newsletter.sql`) |

## Newsletter endpoints (`Server/`)

| Method | Route | Description |
|---|---|---|
| `POST` | `/api/subscribe` | Subscribe an email address |
| `POST` | `/api/send-newsletter`, `/api/submit-newsletter` | Send a newsletter to subscribers |
| `GET` | `/api/unsubscribe` | Unsubscribe confirmation page |
| `POST` | `/api/unsubscribe/confirm` | Confirm unsubscription |

## Getting started

### Django site

```bash
git clone https://github.com/Code-Growth-Alive/JSD_Project.git
cd JSD_Project/Backend
python3 -m venv env
source env/bin/activate
pip install -r requirements.txt
export DJANGO_SECRET_KEY="change-me" DJANGO_DEBUG=True   # see .env.example
python manage.py migrate
python manage.py runserver
```

Variables: `DJANGO_SECRET_KEY`, `DJANGO_DEBUG` (default `False`), `EMAIL_HOST_PASSWORD`, `DB_PASSWORD` (optional MySQL configuration).

### Newsletter service

```bash
cd JSD_Project/Server
npm install
mysql -u root -p < newsletter.sql
cp .env.example .env      # DB_HOST, DB_USER, DB_PASSWORD, DB_NAME, EMAIL, EMAIL_PASSWORD, PORT
node app.js
```

## License

[MIT](LICENSE) © Code Growth Alive
