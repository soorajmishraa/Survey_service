# Survey Service API

A FastAPI-based REST API for managing surveys, questions, and their options. Built with clean architecture principles using repositories, services, and separate schema layers. Fully containerized with Docker and PostgreSQL.

## Features

- ✅ Create, read, update, and delete surveys
- ✅ Manage questions within surveys
- ✅ Handle survey options/choices
- ✅ PostgreSQL database integration
- ✅ RESTful API with FastAPI
- ✅ Comprehensive error handling
- ✅ Docker and Docker Compose setup
- ✅ Clean architecture (Models → Repositories → Services → Routes)
- ✅ Pydantic schemas for request/response validation
- ✅ Automatic API documentation (Swagger UI)
- ✅ Health check endpoints

## Project Structure

```
Survey_service/
├── app/
│   ├── models/                 # SQLAlchemy ORM models
│   │   ├── survey.py          # Survey model
│   │   ├── question.py        # Question model
│   │   └── option.py          # Option model
│   ├── schemas/               # Pydantic DTOs
│   │   └── survey_schema.py
│   ├── repositories/          # Data access layer
│   │   ├── survey_repository.py
│   │   ├── question_repository.py
│   │   └── option_repository.py
│   ├── services/              # Business logic layer
│   │   ├── survey_service.py
│   │   ├── question_service.py
│   │   └── option_service.py
│   ├── routes/                # API endpoints
│   │   ├── survey_routes.py
│   │   ├── question_routes.py
│   │   └── option_routes.py
│   ├── main.py               # FastAPI app initialization
│   ├── database.py           # Database configuration
│   └── config.py             # App settings
├── Dockerfile                # Docker image configuration
├── docker-compose.yml        # Docker Compose setup
├── requirements.txt          # Python dependencies
├── .env.example             # Environment variables template
└── README.md                # This file
```

## Prerequisites

- Docker & Docker Compose (recommended)
- Python 3.11+
- PostgreSQL 12+ (if running without Docker)

## Quick Start with Docker

### 1. Clone or Navigate to Project

```bash
cd Survey_service
```

### 2. Start Services

```bash
docker-compose up -d
```

This will start:
- PostgreSQL database (port 5432)
- FastAPI application (port 8000)

### 3. Access API

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **Health Check**: http://localhost:8000/health

### 4. Stop Services

```bash
docker-compose down
```

## Local Development Setup

### 1. Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure Environment

```bash
cp .env.example .env
# Edit .env with your database credentials
```

### 4. Setup Database

Ensure PostgreSQL is running and accessible via `DATABASE_URL` in `.env`

### 5. Run Application

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

## API Endpoints

### Survey Management

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/v1/surveys` | Create survey |
| GET | `/api/v1/surveys` | List surveys (paginated) |
| GET | `/api/v1/surveys/{id}` | Get survey details |
| PUT | `/api/v1/surveys/{id}` | Update survey |
| DELETE | `/api/v1/surveys/{id}` | Delete survey |
| GET | `/api/v1/surveys/{id}/stats` | Get survey statistics |
| POST | `/api/v1/surveys/{id}/questions` | Create question |
| GET | `/api/v1/surveys/{id}/questions` | Get survey questions |

### Question Management

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/v1/questions/{id}` | Get question details |
| PUT | `/api/v1/questions/{id}` | Update question |
| DELETE | `/api/v1/questions/{id}` | Delete question |
| GET | `/api/v1/questions/{id}/stats` | Get question statistics |
| GET | `/api/v1/questions/{id}/options` | Get question options |
| POST | `/api/v1/questions/{id}/options` | Create option |

### Option Management

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/v1/options/{id}` | Get option details |
| PUT | `/api/v1/options/{id}` | Update option |
| DELETE | `/api/v1/options/{id}` | Delete option |

## Example Usage

### Create Survey with Questions and Options

```bash
curl -X POST http://localhost:8000/api/v1/surveys \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Customer Satisfaction Survey",
    "description": "Help us improve our service",
    "questions": [
      {
        "question_text": "How satisfied are you?",
        "order": 0,
        "options": [
          {"option_text": "Very Satisfied", "order": 0},
          {"option_text": "Satisfied", "order": 1},
          {"option_text": "Neutral", "order": 2},
          {"option_text": "Dissatisfied", "order": 3}
        ]
      }
    ]
  }'
```

### Get Survey

```bash
curl http://localhost:8000/api/v1/surveys/1
```

### Update Question

```bash
curl -X PUT http://localhost:8000/api/v1/questions/1 \
  -H "Content-Type: application/json" \
  -d '{
    "question_text": "Updated question text"
  }'
```

## Environment Variables

See `.env.example` for all available options:

```
DATABASE_URL=postgresql://user:password@host:port/database
DEBUG=True
```

## Docker Commands

### Build Image

```bash
docker build -t survey-api .
```

### Run Container

```bash
docker run -p 8000:8000 --env-file .env survey-api
```

### View Logs

```bash
docker-compose logs -f api
```

### Access Database

```bash
docker-compose exec postgres psql -U postgres -d survey_db
```

## Database Schema

### Surveys Table
- `id`: Primary key
- `title`: Survey title
- `description`: Survey description
- `created_at`: Timestamp
- `updated_at`: Timestamp

### Questions Table
- `id`: Primary key
- `survey_id`: Foreign key to surveys
- `question_text`: Question content
- `order`: Display order
- `created_at`: Timestamp
- `updated_at`: Timestamp

### Options Table
- `id`: Primary key
- `question_id`: Foreign key to questions
- `option_text`: Option text
- `order`: Display order
- `created_at`: Timestamp
- `updated_at`: Timestamp

## Architecture

This project follows a clean, layered architecture:

1. **Routes Layer**: FastAPI endpoints that handle HTTP requests/responses
2. **Services Layer**: Business logic and validation
3. **Repositories Layer**: Data access abstraction
4. **Models Layer**: SQLAlchemy ORM models
5. **Schemas Layer**: Pydantic DTOs for request/response validation

## Troubleshooting

### Database Connection Error

Ensure PostgreSQL is running and `DATABASE_URL` is correct:
```bash
docker-compose logs postgres
```

### Port Already in Use

Change ports in `docker-compose.yml` or stop conflicting services:
```bash
docker-compose down
```

### Permission Denied (Linux)

Add your user to docker group:
```bash
sudo usermod -aG docker $USER
```

## Future Enhancements

- [ ] User authentication & authorization
- [ ] Survey responses/answers collection
- [ ] Analytics and reporting features
- [ ] Survey templates
- [ ] Multi-language support
- [ ] Advanced filtering and searching
- [ ] WebSocket support for real-time updates
- [ ] Rate limiting
- [ ] Database migrations with Alembic

## Contributing

Guidelines for contributors coming soon.

## License

MIT License - feel free to use this project freely.

## Support

For issues or questions, please check the existing documentation or create an issue in the repository.
# Survey_service
