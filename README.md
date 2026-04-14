# Docker Image Example

Projeto de exemplo com duas aplicações simples, cada uma com seu próprio `Dockerfile`:

- `python/`: API FastAPI com endpoint `GET /` na porta `8000`.
- `node/`: servidor HTTP Node.js com resposta "Hello World!" na porta `3000`.

## Estrutura

```text
docker-image-template/
├── python/
│   ├── Dockerfile
│   ├── requirements.txt
│   └── app/
│       └── main.py
└── node/
    ├── Dockerfile
    └── app/
        ├── package.json
        └── src/
            └── index.js
```

## Como rodar

### Python (FastAPI)

Na raiz da pasta `python`:

```bash
docker build -t fastapi-app .
docker run --rm -p 8000:8000 fastapi-app
```

Acesse: `http://localhost:8000`

### Node.js

Na raiz da pasta `node`:

```bash
docker build -t node-app .
docker run --rm -p 3000:3000 node-app
```

Acesse: `http://localhost:3000`

## O que e Multi-Stage Build

Multi-stage build e uma tecnica para construir imagens menores e mais seguras separando o processo em estagios.

No `node/Dockerfile`, o fluxo atual e:

1. **Builder (`node:18`)**
   - copia `package.json`
   - instala dependencias com `npm install`
   - copia o restante da aplicacao
2. **Runtime (`node:18-alpine`)**
   - copia apenas o resultado do estagio builder
   - expoe a porta `3000`
   - inicia com `npm start`

### Por que usar multi-stage

- reduz o tamanho da imagem final
- melhora tempo de pull e deploy
- diminui superficie de ataque
- organiza melhor build e runtime

## Observacoes

- O `python/Dockerfile` esta em single stage no momento.
- O `node/Dockerfile` ja usa multi-stage.
- Os caminhos de `COPY` no Dockerfile sao relativos ao contexto de build (normalmente `.` no comando `docker build`).
