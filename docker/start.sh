
nginx -g 'daemon on;'

python3.7 -m gunicorn \
    -w 2 \
    -k uvicorn.workers.UvicornWorker \
    --timeout 600 \
    --keep-alive 600 \
    --limit-request-fields 262144 \
    --limit-request-field_size 0 \
    --graceful-timeout 600 \
    -b 0.0.0.0:3664 \
    server:app_fastapi