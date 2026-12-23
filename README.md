# LLM Engineering Handbook - Full Project

This project contains a small ETL pipeline built with ZenML. The pipeline reads structured data from a JSON file, or text from referenced files, and stores the resulting documents in MongoDB.

## Technology stack

- Python 3.14.9
- Poetry for dependency management
- ZenML for pipeline orchestration
- Bunnet/Pydantic for MongoDB document models
- MongoDB for document storage

## Project structure

```text
full_project/
├── crawler/          # Crawlers that extract source data
├── data/             # Input artifacts and article files
├── models/           # Bunnet document models
├── pipelines/        # ZenML pipeline definitions
├── runtime_configs/  # Pipeline runtime configuration
├── steps/            # ZenML pipeline steps
├── database.py       # MongoDB and Bunnet initialization
├── run.py            # Command-line pipeline runner
└── settings.py       # Project settings placeholder
```

## Prerequisites

- Python 3.14.9
- Poetry
- MongoDB running locally on port `27017`

MongoDB must accept the credentials configured in `database.py`:

- Username: `admin`
- Password: `admin`
- Database: `Manhattan`

You can start a disposable MongoDB container with Docker:

```powershell
docker run --name mongodb -d -p 27017:27017 `
  -e MONGO_INITDB_ROOT_USERNAME=admin `
  -e MONGO_INITDB_ROOT_PASSWORD=admin `
  mongo
```

Stop and remove the container when it is no longer needed:

```powershell
docker stop mongodb
docker rm mongodb
```

## Installation

From the project directory:

```powershell
poetry install
```

Initialize a local ZenML server/dashboard if needed:

```powershell
poetry run zenml login --local
```

## Running the pipeline

The default runtime configuration is `runtime_configs/etl_config.yml`. It points to `data/artifact.json`.

Run the ETL pipeline with:

```powershell
poetry run python run.py pipeline run --config-file runtime_configs/etl_config.yml
```

You can provide an optional run name:

```powershell
poetry run python run.py pipeline run `
  --config-file runtime_configs/etl_config.yml `
  --run-name my-etl-run
```

The pipeline reads the JSON artifact, creates `DataDocument` records, and inserts them into the MongoDB `raw_data` collection.

## Input format

Each item in the JSON artifact must use the `post` or `article` type:

```json
{
  "type": "post",
  "content": "Text content to store"
}
```

For an article stored in a separate file:

```json
{
  "type": "article",
  "content_path": "1.text"
}
```

Referenced article files are read from `data/articles/`.

## ZenML dashboard

To start and open the local ZenML dashboard:

```powershell
poetry run zenml login --local --blocking
```
