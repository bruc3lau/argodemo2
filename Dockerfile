FROM python:3.9-slim

# Set working directory
WORKDIR /app

# Copy the python script into the container
COPY argo_node.py /app/argo_node.py

# Install any dependencies if needed (none for this basic example, but good practice)
# RUN pip install -r requirements.txt

# Specify how the script should be executed when the container starts
ENTRYPOINT ["python", "/app/argo_node.py"]
