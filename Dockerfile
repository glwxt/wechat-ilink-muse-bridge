# wechat-ilink-muse-bridge — standalone daemon in a container.
# The session (login credential!) lives in the /data volume; never bake
# it into the image. First run: do the QR login once (see README),
# then start the daemon.
FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

COPY ilink.py daemon.py ./

RUN groupadd --gid 10001 bridge && useradd --uid 10001 --gid 10001 --no-create-home bridge \
    && mkdir -p /data && chown 10001:10001 /data && chmod 700 /data
USER 10001:10001
ENV PYTHONDONTWRITEBYTECODE=1
ENV ILINK_DATA_DIR=/data
VOLUME ["/data"]

# Default: echo demo. Override `command:` in compose (or `docker run ...
# python3 daemon.py --llm`) for the LLM example handler.
CMD ["python3", "daemon.py", "--echo"]
