FROM python:3.11-slim
WORKDIR /app
RUN pip install --no-cache-dir flask==3.0.3 PyJWT==2.8.0
COPY app.py .
RUN useradd -m -u 1000 ctfuser
USER ctfuser
EXPOSE 5000
ENV JWT_SECRET=CHANGE_ME_IN_PROD
ENV FLAG=flag{INI_CONTOH_JANGAN_DISUBMIT}
CMD ["python", "app.py"]
