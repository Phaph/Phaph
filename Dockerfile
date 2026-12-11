# PoE 2 build optimizer: API + headless Path of Building engine.

# Stage 1: build PoB + LuaJIT + lua-utf8. The full Python image already has git, make and gcc.
FROM python:3.12 AS build
WORKDIR /app
# Empty = the PoB commit pinned in setup.sh. Staging passes another one to try a new PoB (LAUNCH_1.0.md).
ARG POB_REF=
COPY engine/setup.sh engine/setup.sh
RUN engine/setup.sh \
 && rm -rf engine/vendor/LuaJIT/.git engine/vendor/luautf8 engine/vendor/PathOfBuilding-PoE2/.git
# Provisional 1.0 guides (built on 1.0 data before live runs a 1.0 PoB) need the 1.0 tree in the website's tree viewer.
# A PoB without it gets tree.lua from PoB's 1.0 export commit; PoB itself ignores a tree its GameVersions does not list.
RUN T=engine/vendor/PathOfBuilding-PoE2/src/TreeData/1_0; [ -e $T/tree.lua ] || [ -e $T/tree.json ] || { mkdir -p $T \
 && curl -fsSL -o $T/tree.lua https://raw.githubusercontent.com/PathOfBuildingCommunity/PathOfBuilding-PoE2/d6633d6424df8b22258f37c9746130f0bc0a9ed8/src/TreeData/1_0/tree.lua; }

# Stage 2: slim runtime.
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY --from=build /app/engine/vendor engine/vendor
COPY engine engine
COPY api api

ENV JOBS_DB=/data/jobs.sqlite3 \
    JOB_WORKERS=1
VOLUME /data
EXPOSE 8000
CMD ["uvicorn", "api.app:app", "--host", "0.0.0.0", "--port", "8000"]
