FROM python:3.12-slim

# The git commit SHA of this build. CD passes it in; /health returns it so a
# smoke test can prove which build is running.
ARG GIT_SHA=dev
ENV APP_VERSION=$GIT_SHA \
    EDP_DB=/app/data/energy.db \
    EDP_REPORT_DIR=/app/reports \
    EDP_RAG_CORPUS=/app/rag/corpus \
    EDP_RAG_WARM=1 \
    HF_HOME=/app/hf_cache \
    PYTHONUNBUFFERED=1

WORKDIR /app
COPY pyproject.toml README.md ./
COPY src ./src
COPY examples ./examples
COPY tests/fixtures ./sample
COPY rag/corpus ./rag/corpus
# CPU build of torch (the default Linux wheel bundles CUDA and is ~3x larger).
RUN pip install --no-cache-dir torch --index-url https://download.pytorch.org/whl/cpu \
 && pip install --no-cache-dir ".[rag]"
# Download the embedding model at build time, so the container needs no
# network to answer and the model version is fixed in the image.
RUN python -c "from sentence_transformers import SentenceTransformer as S; S('intfloat/multilingual-e5-small', device='cpu')"

# Bake a small real slice of Energinet data into the image (three hours of
# 2026-10-13, saved from the live API). The image is then self contained:
# the same tag always serves the same code, data and model.
RUN edp run --offline --start 2026-10-13T06:00 --end 2026-10-13T09:00 \
      --cache-dir /app/sample/raw --site-csv /app/sample/site_small.csv \
      --db /app/data/energy.db --report-dir /app/reports

COPY scripts/entrypoint.sh /app/entrypoint.sh
# uid 1000 is the user Hugging Face Spaces runs containers as.
RUN useradd --uid 1000 app && chown -R app /app && chmod +x /app/entrypoint.sh
USER app

EXPOSE 8000
CMD ["/app/entrypoint.sh"]
