# Deployment Guide for Evolution of Todo (Phase 3)

This project is configured for seamless deployment on [Vercel](https://vercel.com) as a full-stack application (Next.js Frontend + FastAPI Backend).

## Prerequisites

1.  **Vercel Account**: Sign up at [vercel.com](https://vercel.com).
2.  **PostgreSQL Database**:
    *   Since Vercel Serverless Functions have a read-only filesystem, you **cannot** use SQLite (`todo.db`).
    *   We recommend [Neon](https://neon.tech) or [Vercel Postgres](https://vercel.com/docs/storage/vercel-postgres).

## Environment Variables

You must configure the following Environment Variables in your Vercel Project Settings:

### Backend Configuration
| Variable | Description | Example Value |
|----------|-------------|---------------|
| `DATABASE_URL` | **CRITICAL**: Connection string to your Postgres DB | `postgresql://user:pass@ep-host.region.aws.neon.tech/neondb?sslmode=require` |
| `SECRET_KEY` | Secret for cryptographic signing | `your-long-random-secret-string` |
| `OPENAI_API_KEY` | (Optional) For AI Chat features | `sk-...` |

### Auth Configuration
| Variable | Description | Example Value |
|----------|-------------|---------------|
| `BETTER_AUTH_SECRET` | Secret key for auth | Generated UUID or random string |
| `BETTER_AUTH_URL` | The URL of your deployed app | `https://your-project-name.vercel.app` |

### Frontend Configuration
| Variable | Description | Example Value |
|----------|-------------|---------------|
| `NEXT_PUBLIC_API_URL` | URL for the backend API | `https://your-project-name.vercel.app/api` |

## Deployment Steps

1.  Push your code to GitHub.
2.  Import the repository in Vercel.
3.  Vercel should automatically detect **Next.js**.
4.  Add the Environment Variables listed above.
5.  Click **Deploy**.

## Troubleshooting

-   **404 on /api/**: Ensure `vercel.json` rewrites are active (already configured in repo).
-   **Database Errors**: Check your `DATABASE_URL`. Ensure you ran migrations (the app attempts to `init_db` on startup, but for Postgres you might need to ensure the schema is compatible).
