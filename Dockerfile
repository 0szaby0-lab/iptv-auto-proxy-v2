FROM node:20-slim

WORKDIR /app

# Rendszerfüggőségek (Python3, pip, ca-certificates, curl)
RUN apt-get update && apt-get install -y --no-install-recommends \
    python3 \
    python3-pip \
    ca-certificates \
    curl \
    && rm -rf /var/lib/apt/lists/*

# curl_cffi és cfsolve-python v0.1.4 telepítése
RUN pip3 install --no-cache-dir --break-system-packages curl_cffi cfsolve-python==0.1.4

# Node.js függőségek telepítése
COPY package*.json ./
RUN npm install --production

# Projektfájlok bemásolása
COPY . .

ENV PORT=3000
EXPOSE 3000

CMD ["node", "server.js"]
