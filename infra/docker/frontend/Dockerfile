# syntax=docker/dockerfile:1.7@sha256:a57df69d0ea827fb7266491f2813635de6f17269be881f696fbfdf2d83dda33e

FROM node:24.22.3-bookworm-slim@sha256:dc26ae92c9fb15cf6b1d63e20f0944b2efe0f115b20e00be48fb23fceb061c54 AS dependencies

WORKDIR /app

COPY frontend/package.json frontend/package-lock.json ./
RUN npm ci

FROM node:24.22.3-bookworm-slim@sha256:dc26ae92c9fb15cf6b1d63e20f0944b2efe0f115b20e00be48fb23fceb061c54 AS build

ARG IMPERATOR_API_ORIGIN=http://backend:8080
ARG IMPERATOR_RUNTIME_PROFILE=docker-compose

ENV IMPERATOR_API_ORIGIN=${IMPERATOR_API_ORIGIN} \
    IMPERATOR_RUNTIME_PROFILE=${IMPERATOR_RUNTIME_PROFILE} \
    NEXT_TELEMETRY_DISABLED=1

WORKDIR /app

COPY --from=dependencies /app/node_modules ./node_modules
COPY frontend/ ./

RUN npm run build

FROM node:24.22.3-bookworm-slim@sha256:dc26ae92c9fb15cf6b1d63e20f0944b2efe0f115b20e00be48fb23fceb061c54 AS runtime

ARG VCS_REF
ARG IMPERATOR_API_ORIGIN=http://backend:8080
ARG IMPERATOR_RUNTIME_PROFILE=docker-compose

ADD --checksum=sha256:d2f7edfcc7689b9e0761c2742cc824ac86a20768bc5e8057818dc6875291fe76 \
    https://security.debian.org/debian-security/pool/updates/main/p/pcre2/libpcre2-8-0_10.42-1+deb12u2_amd64.deb \
    /tmp/libpcre2-8-0.deb

ADD --checksum=sha256:d7d1943aec9597629bf73075efcc5ef6dc9bda96d78e80d843156ecd448478b8 \
    https://security.debian.org/debian-security/pool/updates/main/p/perl/perl-base_5.36.0-7+deb12u4_amd64.deb \
    /tmp/imperator-perl-base.deb

RUN set -eu; \
    dpkg --install /tmp/libpcre2-8-0.deb /tmp/imperator-perl-base.deb; \
    rm -f /tmp/libpcre2-8-0.deb /tmp/imperator-perl-base.deb /var/log/dpkg.log; \
    rm -rf \
        /opt/yarn-v1.22.22 \
        /usr/local/lib/node_modules/corepack \
        /usr/local/lib/node_modules/npm; \
    rm -f \
        /usr/local/bin/corepack \
        /usr/local/bin/npm \
        /usr/local/bin/npx \
        /usr/local/bin/pnpx \
        /usr/local/bin/yarn \
        /usr/local/bin/yarnpkg

# CVE-2026-109518: update only APT and its matching runtime library.
ADD --checksum=sha256:796fc7fe18866f5b1fb27a115d7339e549d71b7ddbc15b8d6fc4226c243e96d1 \
    https://security.debian.org/debian-security/pool/updates/main/a/apt/apt_2.6.2_amd64.deb \
    /tmp/imperator-apt.deb
ADD --checksum=sha256:023a7017b75295fc7037c7a4352847f9516a36a82cc5e1650d6832d238860913 \
    https://security.debian.org/debian-security/pool/updates/main/a/apt/libapt-pkg6.0_2.6.2_amd64.deb \
    /tmp/imperator-libapt-pkg6.0.deb

RUN dpkg --install /tmp/imperator-apt.deb /tmp/imperator-libapt-pkg6.0.deb \
    && test "$(dpkg-query --showformat='${Version}' --show apt)" = "2.6.2" \
    && test "$(dpkg-query --showformat='${Version}' --show libapt-pkg6.0)" = "2.6.2" \
    && rm -f /tmp/imperator-apt.deb /tmp/imperator-libapt-pkg6.0.deb /var/log/dpkg.log

# Bookworm security only: CVE-2025-6020, CVE-2026-124851 and CVE-2026-85091.
ADD --checksum=sha256:2cc3411d70739d7f09ee8f1dd145903320294e36bf6bda3cb56dd25eb9a8505f \
    https://security.debian.org/debian-security/pool/updates/main/p/pam/libpam0g_1.5.2-6+deb12u3_amd64.deb \
    /tmp/imperator-libpam0g.deb
ADD --checksum=sha256:085074025fc11242d320d0aea861f614e075cf80a273024666b950ffe0411f51 \
    https://security.debian.org/debian-security/pool/updates/main/p/pam/libpam-modules-bin_1.5.2-6+deb12u3_amd64.deb \
    /tmp/imperator-libpam-modules-bin.deb
ADD --checksum=sha256:70df6c0f65623896680c3b1199b980fdac9f2274bdfcb24685eca1100644db1d \
    https://security.debian.org/debian-security/pool/updates/main/p/pam/libpam-modules_1.5.2-6+deb12u3_amd64.deb \
    /tmp/imperator-libpam-modules.deb
ADD --checksum=sha256:7781327aaebee1fc215eeb280385385122a424b964169ca48763f26390aba509 \
    https://security.debian.org/debian-security/pool/updates/main/p/pam/libpam-runtime_1.5.2-6+deb12u3_all.deb \
    /tmp/imperator-libpam-runtime.deb
ADD --checksum=sha256:67dc1ee693e5c22b1a2be2bb70d8244b040836ce3f5dd79e006f7806bc3d9f1c \
    https://security.debian.org/debian-security/pool/updates/main/libz/libzstd/libzstd1_1.5.4+dfsg2-5+deb12u1_amd64.deb \
    /tmp/imperator-libzstd1.deb
ADD --checksum=sha256:ad9f1ea0537a32c9eaecc619563a9db596a5dee33afce8393b1083f22d301e1d \
    https://security.debian.org/debian-security/pool/updates/main/z/zlib/zlib1g_1.2.13.dfsg-1+deb12u1_amd64.deb \
    /tmp/imperator-zlib1g.deb

RUN DEBIAN_FRONTEND=noninteractive dpkg --install \
        /tmp/imperator-libpam0g.deb /tmp/imperator-libpam-modules-bin.deb \
    && DEBIAN_FRONTEND=noninteractive dpkg --install \
        /tmp/imperator-libpam-modules.deb \
        /tmp/imperator-libpam-runtime.deb \
        /tmp/imperator-libzstd1.deb \
        /tmp/imperator-zlib1g.deb \
    && test "$(dpkg-query --showformat='${Version}' --show libpam0g)" = "1.5.2-6+deb12u3" \
    && test "$(dpkg-query --showformat='${Version}' --show libpam-modules-bin)" = "1.5.2-6+deb12u3" \
    && test "$(dpkg-query --showformat='${Version}' --show libpam-modules)" = "1.5.2-6+deb12u3" \
    && test "$(dpkg-query --showformat='${Version}' --show libpam-runtime)" = "1.5.2-6+deb12u3" \
    && test "$(dpkg-query --showformat='${Version}' --show libzstd1)" = "1.5.4+dfsg2-5+deb12u1" \
    && test "$(dpkg-query --showformat='${Version}' --show zlib1g)" = "1:1.2.13.dfsg-1+deb12u1" \
    && rm -f \
        /tmp/imperator-libpam0g.deb \
        /tmp/imperator-libpam-modules-bin.deb \
        /tmp/imperator-libpam-modules.deb \
        /tmp/imperator-libpam-runtime.deb \
        /tmp/imperator-libzstd1.deb \
        /tmp/imperator-zlib1g.deb \
        /var/log/dpkg.log /var/cache/ldconfig/aux-cache

LABEL org.opencontainers.image.title="IMPERATOR Decision Review Workspace" \
      org.opencontainers.image.description="IMPERATOR pre-pilot Next.js runtime" \
      org.opencontainers.image.source="https://github.com/Dmillan-dev/ImperatorProyect" \
      org.opencontainers.image.revision="${VCS_REF}" \
      org.opencontainers.image.version="0.1.0"

ENV HOSTNAME=0.0.0.0 \
    IMPERATOR_API_ORIGIN=${IMPERATOR_API_ORIGIN} \
    IMPERATOR_RUNTIME_PROFILE=${IMPERATOR_RUNTIME_PROFILE} \
    NEXT_TELEMETRY_DISABLED=1 \
    NODE_ENV=production \
    PORT=3000

WORKDIR /app

COPY --from=build --chown=node:node /app/.next/standalone ./
COPY --from=build --chown=node:node /app/.next/static ./.next/static

# ECS/Fargate copies these directory permissions into its task-scoped volume.
RUN chown 1000:1000 /tmp && chmod 0700 /tmp
VOLUME ["/tmp"]

USER 1000:1000

EXPOSE 3000

CMD ["node", "server.js"]
