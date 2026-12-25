# Test Plan

- Backend: GET /, GET /api/health, GET /api/modules.
- Soil: valid NPK/pH values; reject pH outside 0-14.
- Crop: before training, expect HTTP 503 with clear training instruction; after training, verify schema and holdout metrics.
- Fertilizer: verify disclaimer appears; no unsupported dose should be shown.
- Weather: test known city, unknown city, and provider timeout.
- Disease: reject non-image, oversized image, and untrained model; test trained model on external holdout images.
- Market: before training expect HTTP 503; validate chronological holdout and avoid random time split.
- Frontend: verify API offline state, form validation, upload error handling, mobile layout.
