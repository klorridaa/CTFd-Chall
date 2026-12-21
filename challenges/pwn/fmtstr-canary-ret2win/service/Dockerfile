FROM ubuntu:24.04
RUN apt-get update && apt-get install -y --no-install-recommends socat && rm -rf /var/lib/apt/lists/*
WORKDIR /app
COPY chall flag.txt ./
RUN chmod 755 /app/chall && chmod 444 /app/flag.txt && (useradd -m -u 1001 ctfuser || true)
USER 1001
EXPOSE 5000
CMD ["socat", "TCP-LISTEN:5000,reuseaddr,fork", "EXEC:/app/chall,stderr"]
