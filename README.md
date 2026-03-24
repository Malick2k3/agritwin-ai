# AgriTwin AI

AgriTwin AI is a farm intelligence platform focused on helping smallholder farmers detect crop health issues early through image-based diagnosis and field-aware recommendations.

## V1 focus

- Farmer authentication and farm ownership
- Farm and field setup
- Leaf image upload for diagnosis
- Disease prediction with confidence, severity, and top-3 results
- Rule-based action recommendations
- Prediction history per farmer and field

## Monorepo layout

- `frontend/` - Next.js application
- `backend/` - FastAPI API and business logic
- `ml/` - model training and inference code
- `docs/` - architecture notes, scope, and decisions

## Guiding principles

- Build one strong farmer workflow before adding side features
- Keep model inference and recommendation logic separated
- Default to secure, explicit ownership boundaries
- Choose patterns that scale without overengineering V1

## Out of scope for V1

- Chatbot experiences
- Sensor ingestion
- Weather integration
- WhatsApp workflows
- Drone analysis

## First milestone

Build one complete vertical slice:

1. Farmer account
2. Farm and field creation
3. Leaf image upload
4. Stored diagnosis result
5. Recommendation and history view
