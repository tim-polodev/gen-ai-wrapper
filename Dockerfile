# 1. Use an official lightweight Python image
FROM python:3.11-slim as base

# 2. Set environment variables
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# 3. Set the working directory
WORKDIR /app

# 4. Install uv (to build dependencies)
RUN pip install uv

# 5. Copy and install dependencies
# This step is separate to leverage Docker's build cache
COPY requirements.txt .
RUN uv pip install --no-cache --system -r requirements.txt

# 6. Copy your application code
COPY . .

# 7. Expose the port your app will run on
EXPOSE 8000

# 8. Command to run your FastAPI app with Uvicorn
# Make sure your main file is 'main.py' and your app instance is 'app'
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
