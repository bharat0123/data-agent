# data-agent

A LangGraph data agent that answers questions about a ride-hailing database and runs simple ETL jobs.

You ask a question in plain English. A router decides whether it is a **SQL** question or an **ETL** task and hands it to the matching sub-agent:

- **SQL analyst** — turns the question into a PostgreSQL query, checks that the query is read-only, runs it, and explains the result.
- **ETL analyst** — extracts data from an API into CSV, JSON, or Parquet, and transforms files with generated pandas code.

```text
question ──> router ──┬──> SQL analyst ──> answer
                      └──> ETL analyst ──> answer
```

## Prerequisites

- [Docker Desktop](https://www.docker.com/products/docker-desktop/)
- Python 3.12+
- [uv](https://docs.astral.sh/uv/)
- An OpenAI API key

## Setup

1. Install dependencies:

   ```bash
   uv sync
   ```

2. Create `.env` from the example and add your OpenAI key:

   ```bash
   cp .env.example .env
   ```

   ```env
   OPENAI_API_KEY=sk-...

   DB_HOST=localhost
   DB_PORT=5433
   DB_USER=data_agent
   DB_PASSWORD=data_agent
   DB_NAME=data_agent
   ```

3. Start PostgreSQL:

   ```bash
   docker compose up -d postgres
   ```

   Docker Postgres listens on host port **5433**, so it doesn't clash with a local Postgres on 5432.

4. Load the ride-hailing data from `data/*.csv`:

   ```bash
   uv run python feed_db.py
   ```

   This creates the `users`, `vehicles`, `rides`, `payments`, and `ratings` tables. It truncates and reloads them on every run.

## Usage

Run the data agent with a built-in example or your own question:

```bash
uv run python main.py                 # SQL example: payment methods and counts
uv run python main.py etl             # ETL example: Pokémon API -> data/extract as CSV
uv run python main.py "Which city has the most riders?"
```

The output shows the question, the route the router picked (`sql` or `etl`), and the final answer.

Each agent can also be run on its own:

```bash
uv run python agents/sql_analyst.py
uv run python agents/etl_analyst.py
```

## Connect to the database

```bash
docker exec -it data-agent-postgres psql -U data_agent -d data_agent
```

Or from your machine, if `psql` is installed (password `data_agent`):

```bash
psql -h localhost -p 5433 -U data_agent -d data_agent
```

## Project layout

```text
agents/
  data_agent.py     Router graph that picks the SQL or ETL agent
  sql_analyst.py    Question -> SQL -> safety check -> run -> answer
  etl_analyst.py    Tool-calling agent for extract and transform jobs
models/schema.py    Pydantic state and structured-output schemas
utils/
  database.py       Postgres connection, schema details, query execution
  etl_tools.py      API extraction, file loading, pandas code execution
  llm_pick.py       Chooses the OpenAI model for each agent
data/               Source CSVs, plus extract/ and transform/ outputs
db/init/            SQL run once when the Postgres volume is first created
feed_db.py          Loads data/*.csv into Postgres
main.py             Entry point for testing the data agent
```

## Docker commands

```bash
docker compose up -d postgres   # start
docker compose ps               # check status
docker compose down             # stop
docker compose down -v          # stop and delete all data
```

After `docker compose down -v`, start Postgres again and re-run `feed_db.py`.

## Notes

- The ETL transform tool runs LLM-generated pandas code with `exec`. Only use it on trusted data and in a local environment.
- The SQL analyst rejects queries the safety judge flags as modifying data, but the database user still has write access.
- Models are configured in `utils/llm_pick.py`. All levels currently use `gpt-6-luna`.
