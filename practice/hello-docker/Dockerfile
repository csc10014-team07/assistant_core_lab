FROM python:3.12-slim # D1: start from an official small Python image
WORKDIR /app # all next commands run in /app inside the image
COPY requirements.txt . # D2a: copy the dependency list
RUN pip install --no-cache-dir -r requirements.txt # D2b: install it
COPY hello_api.py . # D3: copy the code
EXPOSE 8000 # documents the port the app uses
CMD ["uvicorn", "hello_api:app", "--host", "0.0.0.0", "--port", "8000"] # D4: what runs at start