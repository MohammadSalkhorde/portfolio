<div align="center">

<img src="./banner.svg" alt="Developer Portfolio" width="100%">

![Python](https://img.shields.io/badge/Python-1e293b?style=for-the-badge) ![Django](https://img.shields.io/badge/Django-1e293b?style=for-the-badge) ![MySQL](https://img.shields.io/badge/MySQL-1e293b?style=for-the-badge) ![JavaScript](https://img.shields.io/badge/JavaScript-1e293b?style=for-the-badge) ![CSS3](https://img.shields.io/badge/CSS3-1e293b?style=for-the-badge)

</div>

## Overview

My personal portfolio site, with all sections editable from the Django admin.

## Features

- Responsive layout with dark mode
- Projects grid with detail modals
- Contact form with validation and email
- Content managed from the admin panel

## Screenshots

<img src="./assets/demo.png" alt="Developer Portfolio screenshot" width="100%">

## Quick start

```bash
git clone https://github.com/MohammadSalkhorde/portfolio.git
cd portfolio
python -m venv .venv
source .venv/bin/activate    # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cd portfolio
python manage.py migrate
python manage.py runserver
```

## Configuration

Create a `.env` file (see `.env.example`):

| Variable | Purpose |
| --- | --- |
| `SECRET_KEY` | Django secret key |
| `DEBUG` | True for local development |
| `DB_NAME` | MySQL database name |
| `DB_USER` | MySQL user |
| `DB_PASSWORD` | MySQL password |
| `DB_HOST` | MySQL host |
| `DB_PORT` | MySQL port |
| `EMAIL_HOST` | SMTP server |
| `EMAIL_HOST_USER` | SMTP user |
| `EMAIL_HOST_PASSWORD` | SMTP password |

## License

Released under the [MIT License](./LICENSE).

---

<div align="center">

Built by [**Mohammad Salkhorde**](https://github.com/MohammadSalkhorde), Python Backend Developer

[LinkedIn](https://www.linkedin.com/in/mohammad-salkhorde/) | [Email](mailto:m.salkhorde444@gmail.com)

</div>
