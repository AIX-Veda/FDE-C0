# slide_demos

Each file is the code from one slide, ready to run. They don't depend on each other.

```
cd slide_demos
uvicorn hello_fastapi:app --reload
```

Swap `hello_fastapi` for any file name below. Then open http://localhost:8000/docs

| File | Shows |
|---|---|
| `hello_fastapi.py` | the smallest API |
| `routes_params.py` | path and query parameters, route order |
| `models_chat.py` | request/response models and the 422 error |
| `di_settings.py` | Depends and Settings |
| `middleware_demo.py` | CORS, request ID, timing |
| `sse_stream.py` | streaming with Server-Sent Events |
| `background_tasks.py` | BackgroundTasks |
