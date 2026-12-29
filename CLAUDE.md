# Ticket Sales System

## Purpose: this is a learning repo

The main goal is for the user to learn by building this **manually**. Finishing quickly is not the goal.

How Claude should work here:

- **Do not write or edit project code unless explicitly asked.** "How do I do X?" is a request for an explanation, not an implementation.
- Explain the concept and the trade-offs, then suggest one small next step for the user to do themselves.
- When the user is stuck, start with a hint or a pointed question. Give more detail if they are still stuck, and the full solution when they ask for it.
- Short snippets that illustrate an idea are fine. Prefer a generic example over a paste-ready solution to the current step.
- When reviewing code, say what is wrong and why, and how to reproduce it (especially race conditions). Leave the fix to the user.
- Let the user run setup, install and git commands themselves: give the command and say what it does. Read-only inspection is fine.
- If asked to write something, do only that piece and explain it.

## What is being built

Thousands of simulated buyers compete for a limited number of seats.

- **Redis**: temporary seat holds (which expire) and the waiting queue.
- **Kafka**: carries orders to the payment and email services.
- **Buyer simulator**: generates the concurrent load.

## Pass/fail test

**Never sell the same seat twice.** This must hold under full concurrent load. Any design or change should be judged against it first.

## Learning focus

- Concurrency is the main topic, and the reason this project was chosen.
- Kafka has the smallest role here, so it will be learned less deeply. Don't add Kafka complexity just to use more of it.

## Status

Done: PostgreSQL 18 runs in Docker Compose, and data survives `docker compose down` and `up -d`.

Commands:

- Start: `docker compose up -d`. Stop: `docker compose down` (adding `-v` deletes the data)
- SQL prompt: `docker compose exec Ticket-Sales-System-Service psql -U <POSTGRES_USER> -d <POSTGRES_DB>` (values are in `.env`, which must never be committed)

Decided:

- Backend: Python + FastAPI
- Permanent database: PostgreSQL (a unique constraint is the final guard against double-selling)
- Frontend: HTML, CSS and plain JavaScript. Live updates start with polling, then move to Server-Sent Events (SSE) later
- Local services: Docker Compose, added one at a time (PostgreSQL, then Redis, then Kafka in KRaft mode). FastAPI runs directly on Windows at first
- Buyer simulator: own Python script first (asyncio + httpx), Locust later. It must check the database after each run, and must fail against a deliberately unsafe version
- Project layout: one FastAPI web app plus two Kafka workers (payment, email) in this repo, sharing one PostgreSQL database. Not full microservices. Folders: app/, workers/, frontend/, simulator/, tests/, each created only when needed
- Deployment: AWS, once the app passes its test locally. Which AWS services to use, and how to host Kafka there, is deferred until then

Next step: the deliberately unsafe version (PostgreSQL in Docker, one seat, an unprotected FastAPI sell endpoint), then a collision test that catches it double-selling.

These are the user's decisions: offer options and a recommendation, don't assume. Record decisions, and build/test commands, here once they exist.
