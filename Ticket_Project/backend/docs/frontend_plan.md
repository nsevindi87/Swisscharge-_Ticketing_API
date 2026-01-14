# 📝 Project Metadata

- **Author:** Nizami Sevindi  
- **Version:** 1.0.0  
- **Date:** January 2026  
- **Status:** Development  
- **Tech Stack:** Python, FastAPI, Pydantic, Uvicorn, JSON File Storage


# Ticketing API
## 📌 Overview
This project is a simple Ticketing API built as a take-home exercise.

The goal of this API is to provide a minimal backend for managing customer support tickets. It allows clients to:
- Create new support tickets
- List all existing tickets
- Retrieve a single ticket by ID
- Update a ticket
- Delete a ticket

*In a more advanced version of the system, updating and deleting tickets could be restricted based on user roles and business rules.*

The project is intentionally kept small and simple, focusing on:
- Clean API design
- Proper data validation
- Clear separation of concerns
- Readable and maintainable code

This API uses:
- **FastAPI** for building the REST API
- **Pydantic** for data validation and normalization
- A **local JSON file** as a lightweight data store (simulating a database)

It is designed as an MVP-style backend that can easily be extended with a real database and a frontend application in the future.

## 🚀 How to run

### 1. Create and activate virtual environment
```bash
/Ticket_Project/backend python -m venv .venv

On macOS or Linux, activate the virtual environment by running `source .venv/bin/activate`.
On Windows, activate it by running `.venv\Scripts\activate`.

pip install -r requirements.txt

uvicorn app:app --reload
```

Once the server is running, the API will be available at 
- http://127.0.0.1:8000/api

To explore and test all endpoints using the Swagger UI, open this URL in your browser.
- http://127.0.0.1:8000/docs 


## 📚 API Endpoints
| Method | Endpoint               | Path Params        | Body                  | Description               |
|--------|------------------------|--------------------|-----------------------|---------------------------|
| GET    | /tickets               | -                  | -                     | List all tickets          |
| GET    | /tickets/{ticket_id}   | ticket_id (string) | -                     | Get ticket by ID          |
| POST   | /tickets               | -                  | TicketCreate          | Create a new ticket       |
| PATCH  | /tickets/{ticket_id}   | ticket_id (string) | TicketStatusUpdate    | Update ticket status only |
| PUT    | /tickets/{ticket_id}   | ticket_id (string) | TicketUpdate          | Update full ticket        |
| DELETE | /tickets/{ticket_id}   | ticket_id (string) | -                     | Delete a ticket           |


## 🧱 Project Structure
```
Ticket_Project/
└── backend/
   ├── data/
   │  └── ticket.json
   ├── docs/
   │  └── frontend_plan.md
   ├── app.py
   ├── models.py
   ├── requirements.txt
   ├── routes.py
   └── ticket_db.py
```


## 🧪 Example Requests

### Get a single ticket by ID
**Request**
```http
  GET /tickets/{ticket_id}

```

**Response**
```http
{
  "id": "c1a2b3d4-1234-5678-9999-abcdef123456",
  "title": "App crashes on startup",
  "description": "The mobile app closes immediately after opening.",
  "status": "open",
  "created_at": "2026-01-10T18:32:00Z"
}
```

### Create a new ticket
**Request:**
```http
  POST /tickets
  Content-Type: application/json

{
  "title": "App crashes on startup",
  "description": "The mobile app closes immediately after opening."
}
```

**Response (201 Created):**
```http
{
  "id": "c1a2b3d4-1234-5678-9999-abcdef123456",
  "title": "App crashes on startup",
  "description": "The mobile app closes immediately after opening.",
  "status": "open",
  "created_at": "2026-01-10T18:30:00Z"
}
```

### Update ticket status
**Request:**
```http
  PATCH /tickets/{ticket_id}
  Content-Type: application/json

{
  "status": "in_progress"
}
```

**Response (201 Created):**
```http
{
  "id": "c1a2b3d4-1234-5678-9999-abcdef123456",
  "title": "App crashes on startup",
  "description": "The mobile app closes immediately after opening.",
  "status": "in_progress",
  "created_at": "2026-01-10T18:34:00Z"
}
```

## 🧠 Design Decisions

### Project Structure
The frontend will be built as a simple React application using Tailwind CSS for styling.

- **Framework:** React + Vite
- **Styling:** Tailwind CSS
- **Routing:** React-router-dom
- **State Management:** React Context API
- **API Communication:** A small service layer will be used to communicate with the backend endpoints.
- **Base URL:** The backend base URL will be stored in a single configuration variable, and services will only define endpoint paths and required parameters. 
- **Forms:** Forms will be built using a standard React form library (e.g. React Hook Form).
- **Validation:** Both client-side and server-side validation will be used. The frontend will validate required fields and basic rules before sending requests, and backend validation errors (e.g. 422) will be handled and shown to the user.

### Pages
- **Ticket List Page:** Displays all tickets and allows navigation to ticket details.
- **Ticket Detail Page:** Shows a single ticket and allows updating its status or deleting it.
- **Create/Update Ticket Page:** Contains a form to create/update a ticket.

### API Integration
The frontend will communicate with the backend via a small service module. Each function in the service will map to one backend endpoint (get tickets, get ticket by id, create ticket, update status, delete ticket). This keeps HTTP logic out of UI components and makes the code easier to maintain.

### MVP Scope
The focus is on the core functionality only:
- List tickets
- View a ticket
- Create a ticket
- Update ticket status
- Update ticket
- Delete a ticket

### Environment (Local vs Production)
The frontend will support separate configurations for **local** and **production** environments.

- **Local:** Uses a local API base URL (e.g. `http://127.0.0.1:8000/api`)
- **Production:** Uses a production API base URL

The API base URL will be stored in a single config value (e.g. `API_BASE_URL`) so that services only define endpoint paths and required parameters.

### Error Handling (MVP)
Error handling will be implemented in a simple but consistent way:

- The API service layer will handle common HTTP errors and return user-friendly messages.
- **422 Validation Error:** Show field-level errors on the form (or a clear message if field details are not provided).
- **404 Not Found:** Show “Ticket not found” and provide a navigation option back to the list.
- **500 / Network errors:** Show a generic “Error loading or writing tickets from database" message.
- UI will display errors consistently (e.g. an inline warning component and/or a toast message).

### UI Component Library (Internal)
To keep the project maintainable, an internal UI library can be created under a `library/` (or `ui/`) folder. This will contain reusable components that can be used across pages, for example:

- `Button`
- `Card`
- `Table`
- `Input`
- `Select`
- `Warning` / `ErrorBanner`
- `LoadingSpinner`

This approach reduces duplication and makes future changes easier (update once, reflected everywhere).

### Styling and Design Tokens (Tailwind v4 )
Tailwind CSS v4 uses a CSS-first configuration approach. Instead of relying on a `tailwind.config.js` file by default, the main stylesheet becomes the central place where Tailwind is imported and customized. 

- Tailwind is enabled via a single import in the global stylesheet:
  - `@import "tailwindcss";
- Design tokens (colors, spacing, typography, breakpoints, etc.) can be managed centrally using Tailwind’s `@theme` directive. 
- Shared base styles and reusable patterns can be defined using `@layer` 

This ensures colors and styles are managed from a single place and can be updated without touching every component.


## Future Improvements (Out of MVP Scope)

The following features could be added to evolve the MVP into a more complete product:
- **Authentication & Authorization**
  - Login / logout flow
  - Role-based access control (e.g., user vs admin)
  - Separate views/panels for regular users and admins

- **Admin & User Panels**
  - Admin panel for managing all tickets (status updates, assignment, reporting)
  - User panel to view and manage only the user’s own tickets

- **Notifications**
  - Email notifications for ticket status changes (e.g., when a ticket moves to `in_progress` or `closed`)
  - Optional subscription mechanism (user can opt in/out)

- **Testing**
  - Backend: unit tests for validation, data access, and endpoints
  - Frontend: component tests and basic integration tests for core flows

- **Containerization**
  - Dockerfile for backend and frontend
  - Running the app via Docker / Docker Compose for consistent environments

- **CI/CD**
  - Automated pipeline (e.g., GitHub Actions / Azure DevOps)
  - Steps: install, test, build, and deploy
