ARG RUST_IMAGE=docker.io/library/rust:1.92.0-bookworm
ARG CADDY_IMAGE=docker.io/library/caddy:2.10.0-alpine

FROM ${RUST_IMAGE} AS builder
ARG TRUNK_VERSION=0.21.14
ARG WASM_BINDGEN_CLI_VERSION=0.2.108
RUN rustup target add wasm32-unknown-unknown \
    && cargo install trunk --version "${TRUNK_VERSION}" --locked \
    && cargo install wasm-bindgen-cli --version "${WASM_BINDGEN_CLI_VERSION}" --locked
WORKDIR /build
COPY . .
# Trunk invokes Cargo for a large release WASM build. Avoid overlapping rustc
# processes on resource-constrained build hosts; this does not change artifacts.
ENV CARGO_BUILD_JOBS=1
# Upstream Pages publishes a marketing landing page at / and the application
# at /app/. This private runtime intentionally preserves the established
# application URL at /, so reverse-proxy routes and user bookmarks do not
# change during an upstream rollout.
RUN trunk build --release \
    --public-url / \
    --dist dist \
    --html-output index.html \
    web-app.html
# Keep the expensive Trunk result in its own build layer. A packaging guard
# change must not force another full release WASM compilation.
RUN sh scripts/prepare-container-web.sh dist \
    && sh scripts/stamp-container-cache.sh dist

FROM ${CADDY_IMAGE} AS runtime
LABEL org.opencontainers.image.title="Open CAD Studio Web" \
      org.opencontainers.image.description="Rootless static web runtime for Open CAD Studio" \
      org.opencontainers.image.source="https://github.com/matysxx/vitrobud-opencads" \
      org.opencontainers.image.licenses="GPL-3.0-or-later"
# The official Caddy binary carries cap_net_bind_service. Rootless Podman
# correctly refuses to exec that file when the runtime drops every capability
# and enables no-new-privileges. A normal copy has no file capability and is
# sufficient because this stack listens on unprivileged port 8080.
RUN cp /usr/bin/caddy /usr/local/bin/caddy && chmod 0755 /usr/local/bin/caddy
COPY --from=builder /build/dist /srv
COPY container/Caddyfile /etc/caddy/Caddyfile
RUN chmod 0644 /etc/caddy/Caddyfile && chmod -R a=rX /srv
USER 1000:1000
EXPOSE 8080
ENTRYPOINT ["/usr/local/bin/caddy"]
CMD ["run", "--config", "/etc/caddy/Caddyfile", "--adapter", "caddyfile"]
