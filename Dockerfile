FROM python:3.12-slim

# The git commit SHA of this build. CD passes it in; /health returns it so a
# smoke test can prove which build is running.
ARG GIT_SHA=dev
ENV APP_VERSION=$GIT_SHA \
    EDP_DB=/app/data/energy.db \
    EDP_REPORT_DIR=/app/reports \
    PYTHONUNBUFFERED=1

WORKDIR /app
COPY pyproject.toml README.md ./
COPY src ./src
COPY examples ./examples
COPY tests/fixtures ./sample
RUN pip install --no-cache-dir .

# Bake a small real slice of Energinet data into the image (three hours of
# 2026-10-13, saved from the live API). The image is then self contained and
# starts in about a second: the same tag always serves the same code and data.
RUN edp run --offline --start 2026-10-13T06:00 --end 2026-10-13T09:00 \
      --cache-dir /app/sample/raw --site-csv /app/sample/site_small.csv \
      --db /app/data/energy.db --report-dir /app/reports

COPY scripts/entrypoint.sh /app/entrypoint.sh
RUN useradd --uid 10001 app && chown -R app /app && chmod +x /app/entrypoint.sh
USER app

EXPOSE 8000
CMD ["/app/entrypoint.sh"]
