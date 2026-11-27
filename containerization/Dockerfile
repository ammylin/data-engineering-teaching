# ── US City Weather Analysis — Docker Image ───────────────────────────────────
#
# What is a Dockerfile?
#   A Dockerfile is a text file with step-by-step instructions for building
#   a Docker image. Think of it as a recipe.
#
# What is an image?
#   An image is a snapshot of the environment: the operating system, Python
#   version, libraries, and your code — all bundled together. It is the
#   template. It does not "run" by itself.
#
# What is a container?
#   A container is a running instance of an image. You can start many
#   containers from the same image, just as you can run the same program
#   multiple times. Each container is isolated from your local machine.
# ─────────────────────────────────────────────────────────────────────────────

# Start from the official Python 3.12 slim image.
# "slim" means it has Python but not a lot of extras — keeps the image small.
FROM python:3.12-slim

# Set the working directory inside the container.
# All following commands run relative to /app.
WORKDIR /app

# Copy the requirements file first.
# Docker caches each step. By copying requirements before the rest of the code,
# the pip install step is only re-run when requirements.txt actually changes.
COPY requirements.txt .

# Install all Python dependencies.
# --no-cache-dir keeps the image smaller by not saving pip's download cache.
RUN pip install --no-cache-dir -r requirements.txt

# Now copy the rest of the project into the container.
COPY . .

# Default command: run the Python analysis script.
# You can override this when running the container.
CMD ["python", "src/analysis.py"]

