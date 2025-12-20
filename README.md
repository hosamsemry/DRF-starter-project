# Django REST Framework Starter Project

This is a starter template for Django REST Framework (DRF) projects, featuring a modular settings structure for easy local and production configuration.

## Features
- Modular settings: `base.py`, `local.py`, `production.py`
- Docker & Docker compose support 
- Environment variable support via `.env` and `python-dotenv`
- DEBUG flag is managed via `.env` for safe environment switching
- Modern Python tooling: uses uv for fast package management
- Ready for both development and production
- Easily extensible for new DRF projects

## Project Structure
```
project/
    settings/
        base.py        # Shared settings
        local.py       # Local/dev overrides
        production.py  # Production overrides
    __init__.py
    ...
manage.py
Dockerfile
docker-compose.yml
.dockerignore
```

## Package Management with uv
This project uses [uv](https://github.com/astral-sh/uv) for fast and modern Python package management.

### Common uv commands
- **Install dependencies:**
  ```bash
  uv pip install -r requirements.txt  # or use uv pip sync pyproject.toml
  ```
- **Add a package:**
  ```bash
  uv pip install <package-name>
  ```
- **Remove a package:**
  ```bash
  uv pip uninstall <package-name>
  ```
- **Export requirements.txt (optional):**
  ```bash
  uv pip freeze > requirements.txt
  ```

For full usage, see the [uv documentation](https://github.com/astral-sh/uv).

## 🐳 Getting Started with Docker
1. **Clone this repository:**
    ```bash
    git clone <your-repo-url> myproject
    cd myproject
    ```
2. **Create environment variables:**
    copy the example file and adjust it:
    ```bash
    cp .env.example .env
    ```


3. **Build and run containers:**
    ```bash
    docker compose up --build
    ```

4. **Access the app:**
    ```bash
    http://localhost:8000
    ```

## Local Setup (Without Docker)
1. **Clone this repository:**
    ```bash
    git clone <your-repo-url> myproject
    cd myproject
    ```
2. **Create a virtual environment and install dependencies:**
    ```bash
    python -m venv venv
    source venv/bin/activate
    pip install -r requirements.txt
    ```
3. **Configure environment variables:**
    - Copy `.env.example` to `.env` and set your `SECRET_KEY`, `DEBUG`, and other variables as needed.
    - Example `.env`:
      ```env
      SECRET_KEY=your-secret-key
      DEBUG=True
      ```
4. **Run migrations:**
    ```bash
    python manage.py migrate
    ```
5. **Run the development server:**
    ```bash
    python manage.py runserver
    ```

## Switching Environments
- The environment is determined by the `DEBUG` flag in your `.env` file.
    - If `DEBUG=True`, `project.settings.local` is used.
    - If `DEBUG=False`, `project.settings.production` is used.
- You can still override this by setting the `DJANGO_SETTINGS_MODULE` environment variable manually if needed.
    ```bash
    export DJANGO_SETTINGS_MODULE=project.settings.production
    python manage.py runserver
    ```

## Environment Variables
- `SECRET_KEY`: Your Django secret key.
- `DEBUG`: Set to `True` for development or `False` for production. This controls which settings file is loaded.

## License
MIT or your preferred license.
