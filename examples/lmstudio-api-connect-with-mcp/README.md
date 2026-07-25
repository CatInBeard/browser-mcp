# Browser MCP Server: Mass Automation Example

This folder contains an example of how to automate web tasks at scale using an LLM (running locally in LMStudio) combined with the Browser MCP Server attached as plugin in Lmstudio.

## What is this for?
If you have a list params from `data.csv` and you want an AI agent to perform tasks in `prompt.txt` to find information from web and summarizing it, extracting specific data, or verifying information. This setup automates the process by:
1. Reading tasks from `prompt.txt` with params from `data.csv` line-by-line.
2. Sending each task to your local LMStudio LLM.
3. Giving the LLM access to a web browser via the Browser MCP Server (not your standart browser, mcp creates `isolated sandbox browser`).
4. Saving the results back to a `result.csv`.

## How to use this example

### 1. Setup
Ensure you have **Docker** installed. 

### 2. Configure LMStudio
1. Open **LMStudio**.
2. Edit mcp.json: add ```
"browser": {
      "url": "http://localhost:8000/mcp"
    },
``` to mcpServers section
3. Go to the **Local Server** tab.
4. Enable CORS and start the server on port `1234`.
5. Setup authorization.
6. Copy your token to docker-compose.yaml

### 3. Prepare your Task
Navigate to `task/`:
- **`data.csv`**: Place your input data here (e.g., a column named `url`).
- **`prompt.txt`**: Define your instructions here using placeholders that match your CSV headers (e.g., `Visit {url} and summarize the main content`).

### 4. Configure the Environment
Open `examples/lmstudio-api-connect-with-mcp/docker-compose.yml` and update the environment section under `automation`:
- `MODEL_NAME`: Name of your model in LMStudio.
- `API_KEY`: Your LMStudio API key.
- `API_URL`: Use `http://host.docker.internal:1234` (for host-based LMStudio).

### 5. Run the Automation
From the `examples/lmstudio-api-connect-with-mcp/` directory, run:
```bash
docker-compose up --build
```

### 6. Get Results
Once the process finishes, your findings will be appended to `examples/lmstudio-api-connect-with-mcp/task/result.csv`.
