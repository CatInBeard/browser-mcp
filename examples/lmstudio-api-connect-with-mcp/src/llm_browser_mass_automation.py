import os
import asyncio
import time
import pandas as pd
import httpx
import json

API_URL = os.getenv('API_URL', 'http://localhost:1234')
API_KEY = os.getenv('API_KEY', '')
MODEL_NAME = os.getenv('MODEL_NAME', 'qwen/qwen3-vl-8b')
MCP_PLUGIN_ID = os.getenv('MCP_PLUGIN_ID', 'mcp/browser')
INPUT_FILE = os.getenv('INPUT_FILE', 'data.csv')
PROMPT_FILE = os.getenv('PROMPT_FILE', 'prompt.txt')
OUTPUT_FILE = os.getenv('OUTPUT_FILE', 'result.csv')
INITIAL_DELAY = os.getenv('INITIAL_DELAY', '10')
TASK_TIMEOUT = os.getenv('TASK_TIMEOUT', '6000')

async def main():
    with open(PROMPT_FILE, 'r', encoding='utf-8') as f:
        prompt_template = f.read()
    
    df = pd.read_csv(INPUT_FILE)
    
    results = []
    
    async with httpx.AsyncClient() as client:
        # Clear or create file for appending
        pd.DataFrame(columns=list(df.columns) + ['result']).to_csv(OUTPUT_FILE, index=False)
        
        for _, row in df.iterrows():
            prompt = prompt_template
            for col in df.columns:
                prompt = prompt.replace(f"{{{col}}}", str(row[col]))
            
            payload = {
                "model": MODEL_NAME,
                "input": prompt,
                "integrations": [
                    {
                        "type": "plugin",
                        "id": MCP_PLUGIN_ID
                    }
                ]
            }
            
            headers = {
                "Authorization": f"Bearer {API_KEY}",
                "Content-Type": "application/json"
            }
            
            try:
                response = await client.post(API_URL + "/api/v1/chat", json=payload, headers=headers, timeout=int(TASK_TIMEOUT))
                response.raise_for_status()
                data = response.json()
                
            
                last_item = data["output"][-1]
                answer = last_item["content"]
            except Exception as e:
                answer = f"Error: {e}"
                
            row['result'] = answer
            pd.DataFrame([row]).to_csv(OUTPUT_FILE, mode='a', header=False, index=False)
            print(f"Processed and saved: {row.to_dict()}")

if __name__ == "__main__": 
    # Wait for real browser load
    time.sleep(int(INITIAL_DELAY)) 
    asyncio.run(main())