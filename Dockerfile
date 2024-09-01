# Django + React app - Created by Victor Anderssén
# victor.anderssen@abo.fi

# Use Arch Linux as the base image
# To protect ourselves from breaking changes in the Arch Linux base image, we use a specific version !!!
FROM archlinux:base-devel-20240825.0.257728

# Set the working directory inside the container
WORKDIR /app

# Update and install Python, Node.js, PostgreSQL, and other dependencies such as image libraries for Django
RUN pacman -Syu --noconfirm && \
    pacman -S --noconfirm python python-pip python-virtualenv postgresql npm \
    libjpeg-turbo libpng libtiff openjpeg2 libimagequant libwebp libxcb  && \
    rm -rf /var/cache/pacman/pkg/* /var/lib/pacman/sync/*

# Create a virtual environment for Python
RUN python -m venv /app/plantasia-env

# Upgrade pip and install Python dependencies
COPY requirements.txt /app/
RUN /app/plantasia-env/bin/pip install --upgrade pip && \
    /app/plantasia-env/bin/pip install setuptools && \
    /app/plantasia-env/bin/pip install -r /app/requirements.txt

# Install Node.js using nvm, for legacy reasons in the React app, which requires Node.js 16
ENV NVM_DIR /root/.nvm
RUN mkdir -p $NVM_DIR && \
    curl -o- https://raw.githubusercontent.com/nvm-sh/nvm/v0.39.4/install.sh | bash && \
    /bin/bash -c "source $NVM_DIR/nvm.sh && nvm install 16 && nvm use 16"

# Set Node.js and npm environment variables
ENV NODE_PATH $NVM_DIR/versions/node/$(node -v)/lib/node_modules
ENV PATH $NVM_DIR/versions/node/$(node -v)/bin:$PATH

# Build the React app
WORKDIR /app/webshop/webshop-frontend

COPY webshop/webshop-frontend/package*.json ./
RUN /bin/bash -c "source $NVM_DIR/nvm.sh && npm install"

COPY webshop/webshop-frontend /app/webshop/webshop-frontend
RUN /bin/bash -c "source $NVM_DIR/nvm.sh && npm run build"

# Copy the rest of the application code
WORKDIR /app
COPY webshop /app/webshop

# Expose ports for Django and React
EXPOSE 8000

# Run database migrations and collect static files
RUN /app/plantasia-env/bin/python /app/webshop/manage.py migrate && \
    /app/plantasia-env/bin/python /app/webshop/manage.py collectstatic --noinput

# Start the Django server that serves the React app statically
CMD ["/bin/sh", "-c", "/app/plantasia-env/bin/python /app/webshop/manage.py runserver --pythonpath=webshop --settings=webshop.settings 0.0.0.0:8000"]
