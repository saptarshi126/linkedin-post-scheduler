# LinkedIn Post Scheduler API

## Project Overview

The **LinkedIn Post Scheduler API** is a backend application developed using FastAPI that allows users to create, schedule, manage, and automatically publish posts on LinkedIn.

The application integrates with LinkedIn using OAuth 2.0 authentication to authorize users. Scheduled posts are stored in an SQLite database and processed automatically using a background scheduler.

The project includes secure access token storage, retry handling for failed publishing attempts, and post status tracking to support reliable scheduling and publishing.

## Key Features

- **LinkedIn OAuth 2.0 Authentication:** Allows users to authenticate their LinkedIn account.
- **Post Scheduling:** Enables users to schedule LinkedIn posts for a specific date and time.
- **Automatic Publishing:** Processes scheduled posts automatically when their scheduled time is reached.
- **Secure Token Storage:** Encrypts LinkedIn access tokens before storing them in the database.
- **Retry Mechanism:** Retries failed publishing attempts using an exponential backoff strategy.
- **Post Status Tracking:** Tracks scheduled, processing, published, and failed posts.
- **REST API:** Provides endpoints to create and retrieve scheduled posts.
- **Database Integration:** Uses SQLite and SQLAlchemy for persistent data storage.
- **API Documentation:** Provides interactive API documentation through Swagger UI.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming language |
| FastAPI | REST API development |
| SQLite | Database |
| SQLAlchemy | Database ORM |
| APScheduler | Background scheduling |
| Requests | LinkedIn API communication |
| OAuth 2.0 | LinkedIn authentication |
| Fernet Encryption | Secure token storage |
| Uvicorn | Application server |

## Project Architecture

The application follows a modular structure that separates API routes, database models, authentication, scheduling, and publishing logic.

```text
linkedin-post-scheduler/
│
├── app/
│   ├── main.py
│   ├── database.py
│   │
│   ├── models/
│   │   ├── scheduled_post.py
│   │   └── linkedin_token.py
│   │
│   ├── routes/
│   │   ├── posts.py
│   │   └── auth.py
│   │
│   └── services/
│       ├── linkedin_service.py
│       ├── scheduler_service.py
│       ├── retry_service.py
│       └── token_service.py
│
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

### Architecture Diagram

```mermaid
flowchart TD
    A[User] --> B[FastAPI Application]
    B --> C[LinkedIn OAuth Authentication]
    B --> D[Posts API]

    C --> E[Token Encryption Service]
    E --> F[(SQLite Database)]

    D --> F

    G[APScheduler Background Worker] --> F
    G --> H[Retry Service]
    H --> I[LinkedIn API]

    I --> G
    G --> F
```

### Module Description

- **main.py:** Initializes the FastAPI application, registers routes, and starts the background scheduler.
- **database.py:** Configures the SQLite database connection and SQLAlchemy session.
- **scheduled_post.py:** Defines the database model for scheduled posts.
- **linkedin_token.py:** Defines the database model for LinkedIn access tokens.
- **posts.py:** Handles post creation and retrieval API requests.
- **auth.py:** Manages LinkedIn OAuth authentication and callback handling.
- **linkedin_service.py:** Handles communication with LinkedIn APIs.
- **scheduler_service.py:** Checks for scheduled posts and processes them when their scheduled time arrives.
- **retry_service.py:** Handles retry attempts when post publishing fails.
- **token_service.py:** Encrypts and decrypts LinkedIn access tokens.

## Application Workflow

1. The user authenticates their LinkedIn account using OAuth 2.0.
2. The application receives the LinkedIn access token.
3. The access token is encrypted and stored in the database.
4. The user creates a post and specifies the scheduled date and time.
5. The post is saved in SQLite with a scheduled status.
6. APScheduler periodically checks for posts whose scheduled time has arrived.
7. The application retrieves the stored access token and attempts to publish the post.
8. If publishing is successful, the post status is updated to published.
9. If publishing fails, the retry mechanism attempts to publish the post again.
10. If all retry attempts fail, the post status is updated to failed.

## Installation and Setup

### Prerequisites

- Python 3.10 or later
- pip
- Git
- LinkedIn Developer Application credentials

### 1. Clone the Repository

```bash
git clone <your-github-repository-url>
cd linkedin-post-scheduler
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the virtual environment.

**macOS / Linux:**

```bash
source venv/bin/activate
```

**Windows:**

```bash
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root directory.

```env
LINKEDIN_CLIENT_ID=your_linkedin_client_id
LINKEDIN_CLIENT_SECRET=your_linkedin_client_secret
LINKEDIN_REDIRECT_URI=http://localhost:8000/auth/linkedin/callback
TOKEN_SECRET_KEY=your_fernet_secret_key
```

Replace the placeholder values with your actual LinkedIn application credentials and encryption key.

Generate a Fernet encryption key using:

```bash
python -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())"
```

**Important:** Do not commit the `.env` file or expose LinkedIn credentials and encryption keys in the repository.

### 5. Run the Application

```bash
uvicorn app.main:app --reload
```

The application will run locally at:

http://localhost:8000

## API Documentation

FastAPI automatically generates interactive API documentation.

**Swagger UI:**

http://localhost:8000/docs

**ReDoc:**

http://localhost:8000/redoc

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Check application status |
| GET | `/auth/linkedin` | Start LinkedIn OAuth login |
| GET | `/auth/linkedin/callback` | Handle OAuth callback |
| POST | `/posts` | Schedule a post |
| GET | `/posts` | Retrieve scheduled posts |

## Post Status Lifecycle

| Status | Description |
|---|---|
| scheduled | The post is waiting for its scheduled time. |
| processing | The application is attempting to publish the post. |
| published | The post was successfully published on LinkedIn. |
| failed | The post could not be published after available attempts. |

## Database

The application uses SQLite for persistent data storage.

### Database Schema

#### Scheduled Posts Table

| Column | Data Type | Description |
|---|---|---|
| id | Integer | Primary key |
| content | String | LinkedIn post content |
| scheduled_time | DateTime | Scheduled publishing time |
| status | String | Current post status |
| attempts | Integer | Number of publishing attempts |
| linkedin_post_id | String | LinkedIn post identifier |
| created_at | DateTime | Record creation time |

#### LinkedIn Tokens Table

| Column | Data Type | Description |
|---|---|---|
| id | Integer | Primary key |
| access_token | String | Encrypted LinkedIn access token |

## Error Handling and Reliability

The application includes basic error handling to manage publishing failures.

- Failed API requests are logged.
- Publishing attempts are retried up to three times.
- Retry delays increase exponentially.
- Post status is updated based on the publishing result.
- Posts in processing status are not selected again by the scheduled-post query.

## Future Enhancements

- Update and delete scheduled posts
- Support multiple LinkedIn accounts
- Add user-level authentication and authorization
- Implement stronger duplicate-publishing prevention
- Add automated unit and integration tests
- Add a frontend dashboard
- Deploy the application to a cloud platform

## Conclusion

The LinkedIn Post Scheduler API demonstrates the implementation of a backend scheduling system using FastAPI, SQLAlchemy, SQLite, and APScheduler.

The project combines API development, OAuth authentication, database management, background task scheduling, token encryption, and retry handling into a modular backend application.

It provides a foundation for automating LinkedIn content publishing while maintaining a clear and maintainable project structure.

## Author

**Saptarshi Kundu**

B.Tech Computer Science Engineering – Artificial Intelligence and Machine Learning

