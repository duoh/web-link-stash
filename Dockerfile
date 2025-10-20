# Use an official Python runtime as a parent image
FROM python:3.12-slim

# Set the working directory in the container
WORKDIR /app

# Copy the requirements file into the container at /app
COPY requirements.txt .

# Install any needed packages specified in requirements.txt
# --no-cache-dir makes the image smaller
RUN pip install --no-cache-dir -r requirements.txt

# Download the NLTK data needed by the application
RUN python -m nltk.downloader punkt punkt_tab stopwords

# Copy the rest of your application's code into the container
COPY . .

# Tell the container to listen on port 8080
EXPOSE 8080

# Define the command to run your app using gunicorn
# This is the production server
CMD ["gunicorn", "--bind", "0.0.0.0:8080", "--timeout", "120", "app:app"]

