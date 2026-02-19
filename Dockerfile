FROM python:3.14-alpine AS development

WORKDIR /app

COPY . .

RUN pip install --upgrade pip && \
  pip install --no-cache-dir -r requirements.txt

ENTRYPOINT ["/app/docker/entrypoint.sh"]

CMD ["pytest"]
