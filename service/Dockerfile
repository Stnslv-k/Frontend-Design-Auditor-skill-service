FROM node:22-bookworm-slim AS assets
WORKDIR /assets
COPY package*.json ./
RUN npm ci --ignore-scripts --omit=dev
FROM python:3.12-bookworm
WORKDIR /app
COPY requirements.txt .
ENV PLAYWRIGHT_BROWSERS_PATH=/ms-playwright PYTHONDONTWRITEBYTECODE=1
RUN pip install --no-cache-dir -r requirements.txt
RUN sed -i 's|http://deb.debian.org|https://deb.debian.org|g' /etc/apt/sources.list.d/debian.sources \
    && python -m playwright install --with-deps --only-shell chromium \
    && rm -rf /var/lib/apt/lists/* && useradd -m auditor
COPY --from=assets /assets/node_modules/axe-core/axe.min.js /assets/node_modules/axe-core/LICENSE ./vendor/
COPY app.py index.html test_local.py ./
USER auditor
CMD ["uvicorn","app:app","--host","0.0.0.0","--port","8080","--no-proxy-headers"]
