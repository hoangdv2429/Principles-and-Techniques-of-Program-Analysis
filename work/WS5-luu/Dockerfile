# Môi trường build cho 5 repo Java của DevBench (WS5).
# JDK 14 giống Docker của DevEval; thêm redis-server cho repo redis-cache.
FROM adoptopenjdk:14-jdk-hotspot

RUN apt-get update \
 && apt-get install -y --no-install-recommends redis-server \
 && rm -rf /var/lib/apt/lists/*

WORKDIR /repo
