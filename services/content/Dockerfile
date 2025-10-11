FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1

WORKDIR /app

# Fonts for PDF generation (stage 9) and Sinhala/Tamil (stage 17).
RUN apt-get update && apt-get install -y --no-install-recommends fonts-liberation fonts-dejavu-core \
    && rm -rf /var/lib/apt/lists/*

COPY services/content/requirements.txt ./requirements.txt
RUN pip install -r requirements.txt

COPY services/content/content_service ./content_service
COPY authoring ./authoring
COPY content ./content

ENV CONTENT_ROOT=/app/content \n    AUTHORING_ROOT=/app/authoring
EXPOSE 8000
CMD ["uvicorn", "content_service.main:app", "--host", "0.0.0.0", "--port", "8000"]
