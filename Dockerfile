
FROM python:3.11-slim
WORKDIR /app
COPY . /app
RUN pip install --no-cache-dir -e .
# Optional provider extras (uncomment what you need)
# RUN pip install --no-cache-dir 'cyb-llm-benchmark[openai,anthropic,gemini,hf]'
CMD ["bash"]
