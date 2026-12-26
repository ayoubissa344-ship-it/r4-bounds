FROM gcc:13
RUN apt-get update && apt-get install -y --no-install-recommends python3
WORKDIR /app
COPY . .
CMD ["make", "all", "checksums"]
