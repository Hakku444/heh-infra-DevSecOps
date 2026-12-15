FROM python:3.11-slim-bookworm AS builder
WORKDIR /build
COPY app/requirements.txt .
RUN pip install --no-cache-dir --target=/install -r requirements.txt

FROM gcr.io/distroless/python3-debian12:nonroot
WORKDIR /app
ARG APP_VERSION=dev
ENV APP_VERSION=${APP_VERSION} \
    PYTHONPATH=/install \
    PYTHONUNBUFFERED=1
COPY --from=builder /install /install
COPY app/app.py .
EXPOSE 8080
USER nonroot
ENTRYPOINT ["/usr/bin/python3", "-m", "gunicorn", "--bind", "0.0.0.0:8080", "app:app"]