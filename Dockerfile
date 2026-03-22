# Multi-stage build for MBTI CNY Quiz
FROM nginx:alpine

# 複製靜態檔案到 nginx 預設目錄
COPY index.html /usr/share/nginx/html/
COPY images/ /usr/share/nginx/html/images/

# 設定 nginx 配置（支援 SPA routing）
RUN echo 'server { \
    listen 80; \
    server_name _; \
    root /usr/share/nginx/html; \
    index index.html; \
    \
    location / { \
        try_files $uri $uri/ /index.html; \
    } \
    \
    location /images/ { \
        expires 30d; \
        add_header Cache-Control "public, immutable"; \
    } \
}' > /etc/nginx/conf.d/default.conf

EXPOSE 80

CMD ["nginx", "-g", "daemon off;"]
