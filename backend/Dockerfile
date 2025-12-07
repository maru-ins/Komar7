# FROM python:3.11

# WORKDIR /app

# COPY ./app /app

# RUN apt-get update && apt-get install -y nmap build-essential libffi-dev libssl-dev wkhtmltopdf \
# && pip install --upgrade pip \
# && pip install -r requirements.txt \
# && apt-get clean && rm -rf /var/lib/apt/lists/*

#  ENV PYTHONUNBUFFERED=1

# CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]


# FROM python:3.11

# WORKDIR /app

# COPY requirements.txt .
# RUN pip install --no-cache-dir -r requirements.txt

# COPY . .

# CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]


# FROM python:3.12-slim

# WORKDIR /app

# # Install dependency dasar
# RUN apt-get update && apt-get install -y \
#     nmap \
#     build-essential \
#     libffi-dev \
#     libssl-dev \
#     wget \
#     xfonts-75dpi \
#     xfonts-base \
#     && apt-get clean && rm -rf /var/lib/apt/lists/*

# # Install wkhtmltopdf (versi static)
# RUN wget https://github.com/wkhtmltopdf/packaging/releases/download/0.12.6-1/wkhtmltox_0.12.6-1.buster_amd64.deb \
#     && apt-get update \
#     && apt-get install -y ./wkhtmltox_0.12.6-1.buster_amd64.deb \
#     && rm wkhtmltox_0.12.6-1.buster_amd64.deb

# # Copy project
# COPY requirements.txt .
# RUN pip install --upgrade pip && pip install -r requirements.txt

# COPY . .

# CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]



##########  STAGE 1: BUILDER  ##########
FROM python:3.12-bullseye AS builder

WORKDIR /app

# Install dependencies required for compiling Python packages
RUN apt-get update && apt-get install -y \
    build-essential \
    libffi-dev \
    libssl-dev \
    wget \
    xfonts-75dpi \
    xfonts-base \
    && apt-get clean && rm -rf /var/lib/apt/lists/*

# Install wkhtmltopdf static build
RUN wget https://github.com/wkhtmltopdf/packaging/releases/download/0.12.6-1/wkhtmltox_0.12.6-1.buster_amd64.deb \
    && apt-get update \
    && apt-get install -y ./wkhtmltox_0.12.6-1.buster_amd64.deb \
    && rm wkhtmltox_0.12.6-1.buster_amd64.deb

# Copy dependencies
COPY requirements.txt .

# Install Python packages in a temporary folder
RUN pip install --upgrade pip \
    && pip install --prefix=/install -r requirements.txt


##########  STAGE 2: FINAL IMAGE ##########
FROM python:3.12-bullseye

WORKDIR /app

# Install runtime-only OS packages
RUN apt-get update && apt-get install -y \
    nmap \
    libxrender1 \
    libfontconfig1 \
    libxext6 \
    && apt-get clean && rm -rf /var/lib/apt/lists/*

# Copy wkhtmltopdf binary from builder
COPY --from=builder /usr/local/bin/wkhtmltopdf /usr/local/bin/wkhtmltopdf
COPY --from=builder /usr/local/lib/libwkhtmltox* /usr/local/lib/

# Copy installed Python packages
COPY --from=builder /install /usr/local
ENV PYTHONPATH=/usr/local

# Copy backend app
COPY . .

# Expose FastAPI port
EXPOSE 8000

# Command to run the backend
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
