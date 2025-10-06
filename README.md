# Blog Example - Microservices Architecture Sample

This project demonstrates a simple blog backend implementation using microservices architecture principles in Python. It serves as an educational example for understanding microservices concepts and best practices.

## Project Structure

```
blog-example/
├── blog/
│   ├── api/
│   │   ├── posts/           # Posts microservice
│   │   │   ├── controllers.py
│   │   │   ├── models.py
│   │   │   ├── routes.py
│   │   │   └── schemas/
│   │   └── users/           # Users microservice
│   │       ├── controllers.py
│   │       ├── models.py
│   │       ├── router.py
│   │       └── schemas.py
│   ├── app.py              # Application configuration
│   ├── exceptions.py       # Custom exceptions
│   ├── main.py            # Application entry point
│   └── middleware.py      # Custom middleware
├── docker-compose.yaml    # Docker compose configuration
├── Dockerfile            # Docker build instructions
└── pyproject.toml        # Python project dependencies
```

## Features

- Microservices-based architecture
- Separate services for:
  - User management
  - Blog posts and comments
- Docker containerization
- Poetry for dependency management

## Prerequisites

- Python 3.8+
- Docker and Docker Compose
- Poetry (Python package manager)

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd blog-example
```

2. Install dependencies using Poetry:
```bash
poetry install
```

3. Create a `.env` file based on `.env.example`:
```bash
cp .env.example .env
```

## Running the Application

### Using Docker

```bash
docker-compose up --build
```

### Local Development

```bash
poetry shell
python blog/main.py
```

## Project Components

### Users Service
- User registration and authentication
- User profile management
- Located in `blog/api/users/`

### Posts Service
- Blog post creation and management
- Comments functionality
- Located in `blog/api/posts/`

## Contributing

This is an educational project demonstrating microservices architecture. Feel free to:
1. Fork the repository
2. Create a feature branch
3. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.
