FROM node:18-alpine AS build

WORKDIR /app

COPY package*.json ./
RUN npm ci

COPY . .
RUN npm run build

FROM node:18-alpine

RUN npm install -g serve

WORKDIR /app
COPY --from=build /app/dist ./dist

ENV FRONTEND_PORT=3000
EXPOSE 3000

# ponytail: shell form so FRONTEND_PORT expands; serve has no native env-file support
CMD ["sh", "-c", "serve -s dist -l ${FRONTEND_PORT:-3000} --cors --no-clipboard --no-port-switching"]
