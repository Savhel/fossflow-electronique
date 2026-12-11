# FossFLOW + pack d'icônes électronique et électrique
# Base : dépôt FossFLOW maintenu (Abrar74774/FossFLOW, licence MIT), figé sur un commit connu.

# --- 1. Génération du pack d'icônes (SVG isométriques) ---
FROM python:3.13-alpine AS pack
WORKDIR /src
COPY generateur/ generateur/
RUN python3 generateur/build.py

# --- 2. Construction de FossFLOW avec le pack intégré ---
FROM node:24-alpine AS build
RUN apk add --no-cache git
ARG FOSSFLOW_REPO=https://github.com/Abrar74774/FossFLOW.git
ARG FOSSFLOW_REF=fe54c3b
WORKDIR /app
RUN git clone --quiet "$FOSSFLOW_REPO" . && git checkout --quiet "$FOSSFLOW_REF"
RUN --mount=type=cache,target=/root/.npm \
    npm config set fetch-retries 8 && npm config set fetch-retry-maxtimeout 180000 && \
    npm config set fetch-timeout 600000 && npm install --no-audit --no-fund
COPY --from=pack /src/pack/electronique.ts packages/fossflow-app/src/electronique.ts
# Ajoute le pack aux icônes de base, dans les deux points d'entrée de l'application
RUN for f in packages/fossflow-app/src/App.tsx packages/fossflow-app/src/EditorPage.tsx; do \
      sed -i "s#^import isoflowIsopack from '@isoflow/isopacks/dist/isoflow';#&\nimport electronicsPacks from './electronique';#" "$f" && \
      sed -i 's#flattenCollections(\[isoflowIsopack\])#flattenCollections([isoflowIsopack, ...electronicsPacks])#' "$f" && \
      grep -q "isoflowIsopack, ...electronicsPacks" "$f" && grep -q "from './electronique'" "$f" \
      || { echo "Correctif non appliqué sur $f (le code amont a changé)"; exit 1; }; \
    done
# Pas de service worker : il servait une ancienne version après chaque reconstruction
RUN sed -i "s#if (process.env.NODE_ENV === 'production') {#if (false) {#" packages/fossflow-app/src/index.tsx && \
    grep -q "if (false) {" packages/fossflow-app/src/index.tsx \
    || { echo "Correctif service worker non appliqué (le code amont a changé)"; exit 1; }
# Un diagramme enregistré sur le serveur garde la liste d'icônes du moment où il a été sauvé ;
# on y ajoute les icônes apparues depuis, pour qu'elles restent disponibles à l'ouverture
RUN sed -i 's#^      finalIcons = loadedIcons;#      finalIcons = [...loadedIcons, ...iconPackManager.loadedIcons.filter((i: any) => !loadedIcons.some((l: any) => l.id === i.id))];#' packages/fossflow-app/src/App.tsx && \
    grep -q "iconPackManager.loadedIcons.filter((i: any) => !loadedIcons" packages/fossflow-app/src/App.tsx \
    || { echo "Correctif chargement serveur non appliqué (le code amont a changé)"; exit 1; }
# index.html et le service worker ne doivent jamais être servis depuis le cache
RUN sed -i 's@^    # Serve static files@    location ~ ^/(index[.]html|service-worker[.]js)?$ {\n        root /usr/share/nginx/html;\n        add_header Cache-Control "no-cache, no-store, must-revalidate";\n        try_files $uri /index.html;\n    }\n\n&@' nginx.conf && \
    grep -q "no-store" nginx.conf || { echo "Correctif nginx non appliqué"; exit 1; }
RUN npm run build:lib && npm run build:app
COPY correctifs/service-worker.js packages/fossflow-app/build/service-worker.js

# --- 3. Image finale : identique à celle de FossFLOW (nginx + backend de stockage) ---
FROM node:24-alpine
RUN apk upgrade --no-cache && apk add --no-cache nginx openssl su-exec
COPY --from=build /app/packages/fossflow-backend /app/packages/fossflow-backend
WORKDIR /app/packages/fossflow-backend
RUN npm install --omit=dev && npm cache clean --force && \
    rm -rf /usr/local/lib/node_modules/npm /usr/local/bin/npm /usr/local/bin/npx
COPY --from=build /app/packages/fossflow-app/build /usr/share/nginx/html
COPY --from=build /app/nginx.conf /etc/nginx/http.d/default.conf
COPY --from=build /app/docker-entrypoint.sh /docker-entrypoint.sh
RUN chmod +x /docker-entrypoint.sh && mkdir -p /data/diagrams
EXPOSE 80
ENV ENABLE_SERVER_STORAGE=true \
    STORAGE_PATH=/data/diagrams \
    BACKEND_PORT=3001
ENTRYPOINT ["/docker-entrypoint.sh"]
