# Postman

1. Postman -> Import -> choose both JSON files in this folder
2. Top right: pick the **local** environment
3. Start the API (`uvicorn app.main:app --reload`), then open the collection and click **Run**

Streaming (`/chat/stream`) is best shown with `curl -N`, not Postman.
