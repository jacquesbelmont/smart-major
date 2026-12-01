# Smart Major | School Administration System

**Modular Python and Streamlit prototype for school administrative workflows, SQLite persistence and role-based access.**

![Python](https://img.shields.io/badge/Python-3.11-3776AB?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-UI-FF4B4B?logo=streamlit&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-storage-003B57?logo=sqlite&logoColor=white)

## Overview

Built as a new prototype, not an integration with an existing institutional Smart Major system. It separates authentication, authorization, administrative functions and domain modules. The legacy electronic-diary automation directory is a placeholder.

## Modules

| Path | Responsibility |
|---|---|
| `app.py`, `autenticacao_ui.py`, `administracao_ui.py` | Navigation, employee account and administration UI |
| `autenticacao/` | People, accounts, login, sessions, administrator bootstrap |
| `administracao/` | Module catalog, permissions and audit |
| `arquivo_passivo/` | Digital archive workflow |
| `folha_ponto/` | Seven timesheet layouts, versioned calendar and generation |
| `almoxarifado/` | Inventory registration and editing |
| `modulos/` | Placeholder for future integrations |
| `common/` | Shared paths and timezone |
| `dados_privados/` | Local databases, backups and artifacts; never commit |

## Quick start

```bash
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pytest -q
```

On Windows, create the environment with `py -3.11 -m venv .venv` and activate it with `.\.venv\Scripts\Activate.ps1`.

Before first login, create the initial administrator once using a strong local password:

```bash
SMART_MAJOR_BOOTSTRAP_SENHA="replace-with-strong-local-password" \
  python -m autenticacao.bootstrap_master --nome "Your Name" --login "your.login"
python -m streamlit run app.py
```

After login, use the administration UI to assign permissions. A second administrator bootstrap attempt is rejected by the database.

## Security configuration

For password-reset email, configure `SMTP_HOST`, `SMTP_PORT`, `SMTP_USER`, `SMTP_PASSWORD` and `SMTP_FROM` locally. Missing configuration must not be reported as a successful email delivery.

Session tokens are generated with `secrets.token_urlsafe` and stored as digests. Never expose the private data directory or real student/employee records. A network tunnel such as ngrok does not replace authentication or access control.

## Recorded validation

The prior checkpoint documented 63 passing tests: authentication (10), administration (8), digital archive (25), timesheets (10) and inventory (10). Dependency consistency, HTTP 200 startup, SQLite administrator persistence and rejection of repeated bootstrap were also documented. These are historical results; rerun the tests to confirm the current state.

## Known limitations

- The seven timesheet layouts are unofficial structural prototypes; institutional templates are required for fidelity.
- MFA/TOTP enrollment and validation are not implemented.
- Real SMTP delivery and ngrok deployment are unverified.
- Legacy diary automation is not integrated.
- Automated browser interaction tests are not included; prior UI verification was limited to startup and bootstrap.

This is a portfolio prototype, not a validated institutional system. No repository-wide license has been confirmed.

[Author: Jacques Belmont](https://github.com/jacquesbelmont)
