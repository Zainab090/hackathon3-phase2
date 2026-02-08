from setuptools import setup, find_packages

setup(
    name="todo-ai-chatbot",
    version="0.1.0",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    install_requires=[
        "fastapi==0.115.6",
        "uvicorn[standard]==0.32.0",
        "sqlmodel==0.0.22",
        "openai==1.57.4",
        "pydantic==2.10.3",
        "pydantic-extra-types==2.10.0",
        "python-multipart==0.0.20",
        "passlib[bcrypt]==1.7.4",
        "python-jose[cryptography]==3.3.0",
        "better-exceptions==0.3.3",
        "python-dotenv==1.0.1",
        "psycopg2-binary==2.9.10",
        "alembic==1.14.0"
    ],
    extras_require={
        "dev": [
            "pytest",
            "black",
            "flake8",
            "mypy"
        ]
    }
)