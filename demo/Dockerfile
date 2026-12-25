FROM python:3.13-slim
RUN pip install --no-cache-dir prometheus-client==0.26.0
RUN useradd --create-home uraza
WORKDIR /demo
COPY app.py loadgen.py ./
USER uraza
CMD ["python", "app.py"]
