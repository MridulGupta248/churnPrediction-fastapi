# Base Image
FROM python:3.13.9-slim

# Work Directory
WORKDIR /app

# Copy backend code
COPY . .

# Copy the frontend code
#COPY ./frontend ./frontend

# Install Dependencies
RUN pip install --no-cache-dir -r requirements.txt

#Expose the app port
EXPOSE 8000

# CMD Command to run FastAPI with uvicorn
CMD ["uvicorn","main:app","--host","0.0.0.0","--port","8000"]

