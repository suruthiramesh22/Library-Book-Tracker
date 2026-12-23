
# 1. Use Python base image
FROM python:3.13-slim

# 2. Set working directory inside container
WORKDIR /app

# 3. Copy requirements file
COPY requirements.txt .

# 4. Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# 5. Copy project files into container
COPY . .

# 6. Create database folder
RUN mkdir -p /app/data

# 7. Expose Streamlit port
EXPOSE 8501

# 8. Start Streamlit application
CMD ["python", "-m", "streamlit", "run", "app.py", "--server.address=0.0.0.0", "--server.port=8501"]
