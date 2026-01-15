FROM ubuntu:22.04

ARG DEBIAN_FRONTEND=noninteractive

WORKDIR /app

# System dependencies
RUN apt-get update -y && \
    apt-get install -y \
    build-essential \
    git \
    curl \
    jq \
    libgtk2.0-0 \
    libgtk-3-0 \
    libgbm-dev \
    libnotify-dev \
    libgconf-2-4 \
    libnss3 \
    libxss1 \
    libasound2 \
    libxtst6 \
    xauth \
    xvfb \
    tzdata \
    software-properties-common

# Install Python 3.12
RUN add-apt-repository ppa:deadsnakes/ppa -y && \
    apt-get update -y && \
    apt-get install -y \
    python3.12 \
    python3.12-venv \
    python3.12-dev \
    python3-pip

# Make python point to python3.12
RUN ln -s /usr/bin/python3.12 /usr/bin/python

# Install pipenv
RUN pip install --no-cache-dir pipenv

# Install Node.js 22
RUN curl -fsSL https://deb.nodesource.com/setup_22.x | bash - && \
    apt-get install -y nodejs

RUN node --version && npm --version && python --version && pipenv --version

# Copy backend dependency files
COPY Pipfile Pipfile.lock /app/

# Install backend deps
RUN pipenv install --dev --system

# Copy frontend dependency files
COPY package.json package-lock.json /app/

# Install frontend deps
RUN npm ci

# Copy project files
COPY . /app

# Build frontend
RUN npm run build

# App env
ARG APP_ENV
ENV APP_ENV=${APP_ENV}

# Start app
CMD ["npm", "start"]
