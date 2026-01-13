HealthHub - Unified Patient Management System

Project Overview
 HealthHub is a secure, integrated healthcare platform designed to bridge the gap between central national registries and local clinical workflows. Built for the Junior Developer Assessment, the system demonstrates a robust microservices architecture that handles patient data synchronization, consent-based record access, and comprehensive administrative auditing.

Key Value Propositions:
1. Unified Identity: Seamlessly syncs data from a "National Registry" to local facility databases.

2. Privacy First: Implements a strict "Consent Required" gate for all clinical history.

3. Auditability: Transparent logging of all PII (Personally Identifiable Information) access.

---

Tech Stack
 Frontend: React (Vite), Tailwind CSS, Lucide Icons.

 Backend: FastAPI (Python 3.9), SQLAlchemy ORM.

 Database: MariaDB 10.6.

 Security: JWT (JSON Web Tokens), BCrypt password hashing.

 DevOps: Docker, Docker Compose.

Prerequisites
1. Docker Desktop (includes Docker Compose)

2. Git (for repository cloning)

3. An internet connection (for initial image pulling)

Installation & Setup
 Cloned the Repository
 git clone <https://github.com/Karen-boo/healthhub>
                    
 Environment Configuration: Created the rest of the folders and files.

How to Run with Docker (One Command)
    To start the entire ecosystem (Frontend, Backend, Database, and Registry) simultaneously: docker-compose up --build
    Access the Application:

        Frontend: http://localhost:5173

        Backend API: http://localhost:8000

        API Documentation: http://localhost:8000/docs

Default Test Credentials
   Patient Account: Samuel Mwangi
   Email: samuel@patient.com
   Password: password123

   Healthcare Worker Account: doctor
   Email: doctor@hospital.com
   Password: password123

   Admin Account: admin
   Email: karen@admin.com 
   Password: password123

API Endpoints List
      Authentication
           POST /login: Authenticates users and returns a JWT token.
           POST /register: Creates a new user in the local database.

      Clinical & Registry (Feature 1 & 3)
           GET /patients/search/{id_number}: Searches the local DB; if missing, fetches and syncs from the Mock Registry.
           GET /patients/{id}/history: Fetches clinical visit history (Gatekept by consent).
           POST /patients/{id}/records: Adds a new clinical entry (Diagnosis/Notes).

      Consent & Audit (Feature 2 & 4)
           POST /patients/{id}/consent: Grants access permissions to a provider.
           GET /admin/audit-logs: Retrieves system-wide access logs (Admin only)

Security Measures Implemented
    JWT-Based RBAC: Role-based access is enforced on the backend. A patient cannot access search, and a doctor cannot access admin logs.

    Database Isolation: The MariaDB instance is contained within the Docker network and is not exposed to the public internet.

    Password Hashing: Passwords are never stored in plain text; they are hashed using BCrypt.

    Data Privacy: Clinical records are hidden behind a 403-Forbidden error unless the "Consent Bypass" or active permission is verified.

    Registry API Secret: The Registry service requires a specific header token for data exchange.

Manual Testing Scenarios
      1. Clinical Search (Consent Required)
        Login as Doctor.
        Search for Patient ID: 12345601.
        System displays clinical records (Consent is pre-seeded as Active).

      2. Access Denied
         Try searching for a Patient ID that hasn't granted consent.
         The system will return a 403 Forbidden error.

      3. Compliance Audit
         Login as Admin (karen@admin.com).
         Navigate to the Audit Trail dashboard.
         Observe the logs showing the Doctor's previous search actions.

Known Limitations or Tradeoffs
    In-Memory Registry: The Mock Registry uses a JSON-based seed file (20 patients) rather than a persistent database to simplify the "one-command" setup requirement.
