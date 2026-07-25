FROM python:3.11-slim

WORKDIR /app

COPY src/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY src/llm_browser_mass_automation.py .

ENTRYPOINT ["python", "llm_browser_mass_automation.py"]
