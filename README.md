# Django Blog Application

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-REST_API-092E20)
![Status](https://img.shields.io/badge/status-modernization-orange)

A REST-based publishing platform for articles, categories, comments and user accounts. Originally developed as a Django learning project, now being modernized into a portfolio-ready full-stack application.

## Features

- Article creation, editing, deletion and draft/published states.
- Public article discovery with search, category filtering and ordering.
- Article detail endpoint and image fields.
- Token authentication and ownership-based permissions.
- Staff-managed categories, Django admin and Swagger documentation.
- Comment, like and view data models.
- Regression tests for discovery and authorization (execution pending).

## Architecture

```mermaid
flowchart LR
    Client --> API[Django REST Framework]
    API --> Blog[Blog app]
    API --> User[User app]
    Blog --> DB[(Database)]
    User --> DB
```

## Local development

Requires Python 3.11 and pip. Existing dependency versions are legacy and scheduled for upgrade.

```bash
git clone -b modernization-v1 https://github.com/cavusogluercument/djangoblogapplication.git
cd djangoblogapplication
python -m venv .venv
```

Activate the environment: Windows PowerShell: `.venv\Scripts\Activate.ps1`; Linux/macOS: `source .venv/bin/activate`.

```bash
pip install -r requirements.txt
```

Copy `.env.example` to `.env` and set a unique local secret key. Use `ENV_NAME=dev` for SQLite development.

```bash
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## Frontend development

The Journal interface uses React, TypeScript, Vite and custom responsive CSS. Start Django on port 8000 first, then in a separate terminal:

```bash
cd frontend
npm install
npm run dev
```

Open http://localhost:5173. The Vite development proxy forwards API and media requests to Django.

Production frontend build: `npm run build`.

GitHub Actions checks Django and builds the frontend on pushes and pull requests. Results must be verified before release.

## Author workspace

Select **Write a story** in the frontend to sign in with an existing Django user account, create a draft or publish an article. Authentication tokens are held in component memory rather than persistent browser storage. Reloading or closing the workspace clears the local session state. Use Sign out to request server-side logout.

Account registration is available in the workspace. The workspace also lists the signed-in author's articles and supports editing and deletion. Advanced analytics and engagement workflows remain planned. The initial workspace has not yet been runtime-tested.

## API reference

| Method | Endpoint | Purpose |
| --- | --- | --- |
| GET | /blog/blogListCV/ | List visible articles |
| GET | /blog/posts/1/ | Article detail |
| GET | /blog/categoryListCV/ | Categories |
| POST | /blog/blogCreateCV/ | Create article |
| PATCH | /blog/blogUpdateCV/1/ | Edit article |
| DELETE | /blog/blogDeleteCV/1/ | Delete article |
| POST | /user/register/ | Register |
| POST | /user/auth/login/ | Authenticate |
| GET | /swagger/ | Interactive API documentation |

Discovery example: `/blog/blogListCV/?search=robotics&category=Engineering&ordering=-published_date`.

Authenticated requests use the header `Authorization: Token YOUR_TOKEN`.

## Article engagement

Authenticated clients can create comments using the existing comment API. Comments require non-empty content and a published article. Use GET or PUT `/blog/posts/1/like/` with a token to read or set the current user's like state. PUT accepts `{"liked": true}` or `{"liked": false}`. Repeated requests set the same state rather than toggling it. The article detail interface supports authenticated likes and comments.

## Docker Compose (local development)

Copy .env.example to .env and set SECRET_KEY and SQL_PASSWORD, then run:

```bash
docker compose up --build
```

Frontend: http://localhost:5173. API: http://localhost:8000. PostgreSQL data and uploaded media use named volumes. This configuration is for local development, not a hardened production deployment.

## Testing

```bash
python manage.py check
python manage.py test
```

The modernization branch is under development; test results and deployment readiness have not yet been verified.

## Roadmap

- [x] Repository structure and configuration improvements
- [x] Draft visibility and ownership rules
- [x] Search, filtering and detail API
- [x] Initial regression test cases
- [x] Initial CI workflow
- [ ] Dependency upgrades and verified CI
- [x] Initial responsive React / TypeScript frontend
- [x] Initial author sign-in and article creation workspace
- [x] Account registration interface and password validation
- [x] Author article listing, editing and deletion interface
- [ ] Advanced dashboard analytics and engagement workflows
- [x] Local Docker Compose configuration with PostgreSQL
- [ ] Production deployment and verified screenshots

## Türkçe

Django REST Framework ile geliştirilen blog yönetim uygulaması. Makale, kategori, kullanıcı ve yorum altyapısı içerir. Modernizasyon sürecinde güvenlik, API, test ve kullanıcı arayüzü geliştirilmektedir.

## Author

[Ercüment Çavuşoğlu](https://github.com/cavusogluercument)


## Application screenshots

Captured from the running application using Chromium and seeded demo data. [Download the verified screenshot artifact](https://github.com/cavusogluercument/djangoblogapplication/actions/runs/50504328553/artifacts/17316042206). Repository image previews appear after the screenshot publishing workflow completes.

| Home | Dark mode |
| --- | --- |
| ![Home](docs/screenshots/home.png) | ![Dark mode](docs/screenshots/dark.png) |

| Article | Author workspace |
| --- | --- |
| ![Article](docs/screenshots/article.png) | ![Author workspace](docs/screenshots/author.png) |

<img src="docs/screenshots/mobile.png" alt="Mobile layout" width="320">

### Reader bookmarks

Save stories and filter the current article list to saved stories. Bookmarks persist in browser local storage; they are not synchronized across devices or accounts.

The author workspace shows published and draft totals. Authentication is shared between the workspace and article engagement controls for the current page session.
