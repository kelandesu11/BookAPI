# BookAPI

## Run with Docker Compose

From the project folder, run:

```bash
docker compose up --build
```

After startup:

- API root: `http://localhost:8000/`
- Swagger docs: `http://localhost:8000/docs`

The API container runs FastAPI with Uvicorn.
The database runs in a separate PostgreSQL container.
Docker Compose passes the PostgreSQL `DATABASE_URL` into the API container.
Tables are created automatically on startup through `init_db()`.

## Notes

- PostgreSQL data is stored in the `postgres_data` Docker volume.
- The API waits for PostgreSQL using a Compose health check.
- Local non-Docker development can still use the `.env` file.
