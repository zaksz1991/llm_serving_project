# LLM FastAPI Serving Project

## Architecture
This project follows a modular design:
- `models.py`: Encapsulates the HuggingFace `pipeline` for TinyLlama-1.1B.
- `main.py`: Provides a FastAPI REST endpoint to handle inference requests.
- `client.py`: Provides an interactive Streamlit UI with persistent chat history.

## Performance Audit
- **CPU vs GPU Latency:** Running on CPU, inference took approximately 2-4 seconds per response. GPU acceleration would significantly reduce this, but for local deployments, CPU is the primary bottleneck.
- **Optimization:** To improve speed, I recommend **4-bit quantization** via `bitsandbytes`, which reduces the memory footprint and increases generation speed on standard consumer CPUs.

## Business Use Case
This chatbot could be deployed as a **customer support assistant** for small businesses, providing instant, persona-aligned answers to common FAQ inquiries, significantly reducing response wait times.

## Security Considerations
- **Prompt Injection:** As this system accepts user input directly, it is vulnerable to prompt injection. Future iterations should include input sanitization and length limits to mitigate risks.