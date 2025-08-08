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
WATSONX_URL=https://us-south.ml.cloud.ibm.com
WATSONX_APIKEY=zzmKw41sE5uboG6DCrW5_CMV90WIQIjIUnOIJS3rWUGS
WATSONX_PROJECT_ID=ee31d090-0317-46b5-9231-29836e553412
WATSONX_MODEL_ID=watsonx/ibm/granite-13b-chat-v2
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
