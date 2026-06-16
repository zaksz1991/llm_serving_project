# LLM FastAPI Serving Project
## Architecture
This project uses a modular client-server architecture. `models.py` handles inference, `main.py` provides the FastAPI endpoint, and `client.py` serves the Streamlit UI.
## Latency Audit
Local latency was approximately [X] seconds per query.
## Optimization
To improve performance for production, I recommend model quantization (e.g., 4-bit) to reduce CPU load.