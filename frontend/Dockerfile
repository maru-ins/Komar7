# ============================
# 1) BUILD STAGE
# ============================
FROM node:20-alpine AS builder

WORKDIR /app

COPY package.json package-lock.json* ./
RUN npm install

COPY . .
RUN npm run build


# ============================
# 2) PRODUCTION STAGE (NGINX)
# ============================
FROM nginx:stable-alpine

# Hapus default config
RUN rm -rf /usr/share/nginx/html/*

# Copy hasil build Vite → folder HTML Nginx
COPY --from=builder /app/dist /usr/share/nginx/html

# Copy config Nginx custom (kalau kamu punya)
# Jika ada, gunak
