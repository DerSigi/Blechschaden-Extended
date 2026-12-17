FROM nginx:1.27-alpine
COPY nginx.conf /etc/nginx/conf.d/default.conf
COPY html/ /usr/share/nginx/html/
HEALTHCHECK --interval=60s --timeout=3s CMD wget -qO- http://127.0.0.1/health || exit 1
