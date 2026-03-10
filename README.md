# Acronym Decipherer

A full-stack application that helps you understand and decipher acronyms using AI-powered assistance. The project combines a Django REST API backend with a React frontend.

## Features

- **User Authentication**: Register and login securely with JWT tokens
- **AI-Powered Acronym Deciphering**: Uses Google Generative AI to understand and explain acronyms
- **Conversation History**: Keep track of your acronym queries and results
- **RESTful API**: Clean and efficient API endpoints for all operations

## Project Structure

```
Quiz5/
├── backend/                    # Django REST API
│   ├── acronymDecipherer/     # Main Django project
│   ├── authentication/        # User auth app
│   ├── conversations/         # Conversations/queries app
│   ├── src/                   # React frontend source code
│   ├── requirements.txt       # Python dependencies
│   ├── package.json          # Node dependencies
│   └── manage.py             # Django management script
```

## Prerequisites

Before you begin, ensure you have the following installed:

- **Python** 3.8 or higher
- **Node.js** 14 or higher and **npm**
- **pip** (Python package manager)

## Installation

### Backend Setup

1. Navigate to the backend directory:
   ```bash
   cd backend/acronymDecipherer
   ```

2. Create and activate a Python virtual environment:
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. Install Python dependencies:
   ```bash
   pip install -r ../requirements.txt
   ```

4. Apply database migrations:
   ```bash
   python manage.py migrate
   ```

5. Create a superuser (optional, for admin access):
   ```bash
   python manage.py createsuperuser
   ```

### Frontend Setup

1. Navigate to the backend directory (where package.json is located):
   ```bash
   cd backend
   ```

2. Install Node dependencies:
   ```bash
   npm install
   ```

## Running the Application

### Start the Django Backend

1. From the `backend/acronymDecipherer` directory:
   ```bash
   python manage.py runserver
   ```
   The API will be available at `http://localhost:8000`

### Start the React Frontend

1. From the `backend` directory:
   ```bash
   npm start
   ```
   The application will open at `http://localhost:3000`

## Available Commands

### Backend Commands

- `python manage.py runserver` - Start the development server
- `python manage.py makemigrations` - Create database migrations
- `python manage.py migrate` - Apply database migrations
- `python manage.py createsuperuser` - Create an admin user

### Frontend Commands

- `npm start` - Start development server


## Configuration

Create a `.env` file in the `backend` directory with the following variables:

```
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
GOOGLE_API_KEY=your-google-api-key
```

## API Endpoints

- `POST /api/v1/auth/auth/signup/` - Register a new user
- `POST /api/v1/auth/auth/signin/` - Login user
- `POST /api/v1/conversation/` - Chat/create a new message
- `GET /api/v1/conversations/` - Get all conversations
- `GET /api/v1/conversations/{id}/` - Get conversation details

## License

This project is provided as-is for educational purposes.
