# LLM FastAPI Serving Project

## Architecture Overview
This project employs a modular, three-tier architecture to ensure separation of concerns:
- **`models.py`**: Handles AI inference logic using the HuggingFace `pipeline` and `TinyLlama-1.1B`.
- **`main.py`**: Acts as the backend API layer using `FastAPI` to process POST requests.
- **`client.py`**: Provides a stateful, interactive interface using `Streamlit`.

## Action & Performance Reflection

### Latency Analysis (CPU vs. GPU)
- **CPU Execution**: Running this model on a standard CPU results in noticeable latency, typically taking 2-4 seconds per response. This is due to the sequential nature of autoregressive token generation.
- **GPU Acceleration**: Deploying this on a GPU (e.g., NVIDIA T4) would reduce inference latency by a factor of 5-10x, enabling near-instantaneous responses suitable for high-traffic environments.

### Potential Business Use Case
This chatbot is ideally suited for **Automated Customer Support** in the e-commerce sector. By customizing the `system_prompt`, the model can act as a Tier-1 support agent, answering common FAQs regarding shipping, returns, and product availability 24/7, thereby reducing operational overhead.

### Security & Robustness
- **Prompt Injection**: The current implementation is vulnerable to prompt injection, where a user might attempt to override the system persona. Future iterations should implement a sanitization layer.
- **Rate Limiting**: The current endpoint lacks rate limiting, making it susceptible to Denial of Service (DoS) attacks. Implementing middleware (e.g., `slowapi`) would mitigate this risk.
- **Error Handling**: `client.py` should be updated with `try-except` blocks around API calls to gracefully inform the user if the backend server is unreachable.