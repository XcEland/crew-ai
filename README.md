# Financial CrewAI + IBM watsonx Example

## Project Overview
This project demonstrates how to orchestrate multiple AI agents using CrewAI, powered by IBM watsonx, for financial analysis. Agents collaborate to collect data, analyze it, and generate a report.

## Setup Instructions

### 1. Clone the repository
If you haven't already, clone or download this project to your local machine.

### 2. Create and activate a virtual environment
```
python -m venv venv
venv\Scripts\Activate.ps1
```

### 3. Install dependencies
```
pip install -r requirements.txt
```

### 4. Configure credentials
Edit the `.env` file and add your IBM watsonx credentials:
```
WATSONX_URL=YOUR_WATSONX_URL
WATSONX_APIKEY=YOUR_WATSONX_APIKEY
WATSONX_PROJECT_ID=YOUR_WATSONX_PROJECT_ID
WATSONX_MODEL_ID=YOUR_WATSONX_MODEL_ID
```

### 5. Run the project
```
python main.py
```

## Files
- `main.py`: Entry point for running the financial analysis workflow.
- `agents.py`: Defines the CrewAI agents and their roles.
- `tools.py`: Sets up the data collection tools.
- `.env`: Stores IBM watsonx credentials.
- `requirements.txt`: Lists required Python packages.

## Output
The result will be printed to the console after running `main.py`.
