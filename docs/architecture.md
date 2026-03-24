# Architecture

## Core principle

Keep the system split into three responsibilities:

- `frontend/` handles user experience
- `backend/` handles business logic, auth, and persistence
- `ml/` handles model training and inference assets

## High-level flow

1. Authenticated farmer uploads a leaf image from the frontend
2. Backend validates ownership, file type, and size
3. Backend passes the image to the inference layer
4. Inference returns top predictions and confidence scores
5. Backend derives a recommendation from prediction output
6. Backend stores upload, prediction, and recommendation history
7. Frontend renders the result and history views

## V1 decisions

- Monorepo
- Next.js frontend
- FastAPI backend
- PostgreSQL database
- PyTorch model stack
- HTTP-only cookie auth
- Rule-based recommendation layer on top of model output

## Boundaries that should stay clean

- Inference logic should not know about HTTP
- Recommendation rules should not be mixed into controller code
- Ownership checks should live on the backend, never only in the UI
- Storage access should stay behind a service boundary
