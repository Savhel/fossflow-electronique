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
RUN npm run build:lib && npm run build:app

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
