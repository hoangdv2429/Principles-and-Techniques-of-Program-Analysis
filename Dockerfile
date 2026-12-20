# Môi trường chạy bộ kiểm chứng V1.0 (Code/), xem INSTALL.md.
# Ngữ cảnh build là thư mục Code/, không phải gốc repo (gốc repo khoảng 1,4 GB):
#   docker build -t gates-v1 -f Dockerfile Code
# Mặc định chạy 3 kịch bản mẫu (run_demo.py); xem INSTALL.md để chạy đầu vào của mình.
FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

WORKDIR /app/Code
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

# Test của người dùng là code chạy thật: không chạy bằng root.
RUN useradd --create-home runner && mkdir -p /work && chown runner /work
USER runner

CMD ["python", "-B", "run_demo.py", "--out", "/tmp/v1-demo"]
