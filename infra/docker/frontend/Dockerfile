# syntax=docker/dockerfile:1.7@sha256:a57df69d0ea827fb7266491f2813635de6f17269be881f696fbfdf2d83dda33e

FROM node:24.24.0-bookworm-slim@sha256:57701ab7c5e907b8a28c043c4ae5dad66156fc2016bc05602f07d688cf2c0202 AS dependencies

WORKDIR /app

COPY frontend/package.json frontend/package-lock.json ./
RUN npm ci

FROM node:24.24.0-bookworm-slim@sha256:57701ab7c5e907b8a28c043c4ae5dad66156fc2016bc05602f07d688cf2c0202 AS build

ARG IMPERATOR_API_ORIGIN=http://backend:8080
ARG IMPERATOR_RUNTIME_PROFILE=docker-compose

ENV IMPERATOR_API_ORIGIN=${IMPERATOR_API_ORIGIN} \
    IMPERATOR_RUNTIME_PROFILE=${IMPERATOR_RUNTIME_PROFILE} \
    NEXT_TELEMETRY_DISABLED=1

WORKDIR /app

COPY --from=dependencies /app/node_modules ./node_modules
COPY frontend/ ./

RUN npm run build

FROM node:24.24.0-bookworm-slim@sha256:57701ab7c5e907b8a28c043c4ae5dad66156fc2016bc05602f07d688cf2c0202 AS runtime

# CVE-2026-150246: patch only the installed Bookworm shadow packages.
ADD --checksum=sha256:ac9301a38a247104e733d1237de1bf335f7a3c17d390dac7205552e6e5deca58 \
    https://security.debian.org/debian-security/pool/updates/main/s/shadow/login_4.13.1+dfsg1-0+deb12u1_amd64.deb \
    /tmp/imperator-login.deb
ADD --checksum=sha256:f20781e7c046a253514c16d0d3ef2acf7961151952cf3d1e3b44f6d05a6f27f9 \
    https://security.debian.org/debian-security/pool/updates/main/s/shadow/passwd_4.13.1+dfsg1-0+deb12u1_amd64.deb \
    /tmp/imperator-passwd.deb
RUN DEBIAN_FRONTEND=noninteractive dpkg --install /tmp/imperator-login.deb /tmp/imperator-passwd.deb \
    && test "$(dpkg-query --showformat='${Version}' --show login)" = "1:4.13.1+dfsg1-0+deb12u1" \
    && test "$(dpkg-query --showformat='${Version}' --show passwd)" = "1:4.13.1+dfsg1-0+deb12u1" \
    && test -z "$(dpkg --audit)" \
    && rm -f /tmp/imperator-login.deb /tmp/imperator-passwd.deb /var/log/dpkg.log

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

# Authorized Bookworm-only fixes: CVE-2026-136270 (glibc), CVE-2026-53613 (util-linux).
ADD --checksum=sha256:3459e7cff90df2252857d38839cd19260b770e92dacca5696a8be4833a726a5f \
    https://security.debian.org/debian-security/pool/updates/main/g/glibc/libc-bin_2.36-9+deb12u15_amd64.deb \
    /tmp/imperator-libc-bin.deb
ADD --checksum=sha256:292f3899f35d62b04d97a519d099ed474bcf8208b4c2a367a80ed577810c2064 \
    https://security.debian.org/debian-security/pool/updates/main/g/glibc/libc6_2.36-9+deb12u15_amd64.deb \
    /tmp/imperator-libc6.deb
ADD --checksum=sha256:2bb15378c26a9f49594838ce8cfa060716db686ad5c2f19948544885d4c1e4f0 \
    https://security.debian.org/debian-security/pool/updates/main/u/util-linux/bsdutils_2.38.1-5+deb12u4_amd64.deb \
    /tmp/imperator-bsdutils.deb
ADD --checksum=sha256:20d0e4391f05a7223e446cc119ef32d5c94c8de0428ce670f46596bf21f7cc32 \
    https://security.debian.org/debian-security/pool/updates/main/u/util-linux/libblkid1_2.38.1-5+deb12u4_amd64.deb \
    /tmp/imperator-libblkid1.deb
ADD --checksum=sha256:95d66e64efcc91e3fb727d566e6e2c5d4eff03384bf9d18ccd64b21488e4d0cb \
    https://security.debian.org/debian-security/pool/updates/main/u/util-linux/libmount1_2.38.1-5+deb12u4_amd64.deb \
    /tmp/imperator-libmount1.deb
ADD --checksum=sha256:ddfca769625cfe74ff5f5ee7382caba0c9818e5a207b8cf36f6a242b537a806e \
    https://security.debian.org/debian-security/pool/updates/main/u/util-linux/libsmartcols1_2.38.1-5+deb12u4_amd64.deb \
    /tmp/imperator-libsmartcols1.deb
ADD --checksum=sha256:315500f13c5e74bffd953a7aa4ee5a524dfc3e01f385556953f68eac2f5d13eb \
    https://security.debian.org/debian-security/pool/updates/main/u/util-linux/libuuid1_2.38.1-5+deb12u4_amd64.deb \
    /tmp/imperator-libuuid1.deb
ADD --checksum=sha256:ffb73d361b2761e273051eac749c924740f5c8023d2fefa18382ebc3be05f823 \
    https://security.debian.org/debian-security/pool/updates/main/u/util-linux/mount_2.38.1-5+deb12u4_amd64.deb \
    /tmp/imperator-mount.deb
ADD --checksum=sha256:8ebae6da0fee123e5204defcf0726459b8b7780eebe51a2d9c0c7d7389674485 \
    https://security.debian.org/debian-security/pool/updates/main/u/util-linux/util-linux_2.38.1-5+deb12u4_amd64.deb \
    /tmp/imperator-util-linux.deb
ADD --checksum=sha256:21b3b3e3cab69fa0eb0a0d7ff77845b66e0fc3aa7a685c289ad003e8077b0178 \
    https://security.debian.org/debian-security/pool/updates/main/u/util-linux/util-linux-extra_2.38.1-5+deb12u4_amd64.deb \
    /tmp/imperator-util-linux-extra.deb

RUN DEBIAN_FRONTEND=noninteractive dpkg --install \
        /tmp/imperator-libc6.deb /tmp/imperator-libc-bin.deb \
        /tmp/imperator-libblkid1.deb /tmp/imperator-libmount1.deb \
        /tmp/imperator-libsmartcols1.deb /tmp/imperator-libuuid1.deb \
    && DEBIAN_FRONTEND=noninteractive dpkg --install \
        /tmp/imperator-bsdutils.deb /tmp/imperator-mount.deb \
        /tmp/imperator-util-linux-extra.deb /tmp/imperator-util-linux.deb \
    && test "$(dpkg-query --showformat='${Version}' --show libc-bin)" = "2.36-9+deb12u15" \
    && test "$(dpkg-query --showformat='${Version}' --show libc6)" = "2.36-9+deb12u15" \
    && test "$(dpkg-query --showformat='${Version}' --show bsdutils)" = "1:2.38.1-5+deb12u4" \
    && test "$(dpkg-query --showformat='${Version}' --show libblkid1)" = "2.38.1-5+deb12u4" \
    && test "$(dpkg-query --showformat='${Version}' --show libmount1)" = "2.38.1-5+deb12u4" \
    && test "$(dpkg-query --showformat='${Version}' --show libsmartcols1)" = "2.38.1-5+deb12u4" \
    && test "$(dpkg-query --showformat='${Version}' --show libuuid1)" = "2.38.1-5+deb12u4" \
    && test "$(dpkg-query --showformat='${Version}' --show mount)" = "2.38.1-5+deb12u4" \
    && test "$(dpkg-query --showformat='${Version}' --show util-linux)" = "2.38.1-5+deb12u4" \
    && test "$(dpkg-query --showformat='${Version}' --show util-linux-extra)" = "2.38.1-5+deb12u4" \
    && dpkg --audit > /tmp/imperator-dpkg-audit \
    && test ! -s /tmp/imperator-dpkg-audit \
    && rm -f /tmp/imperator-dpkg-audit \
        /tmp/imperator-libc-bin.deb \
        /tmp/imperator-libc6.deb \
        /tmp/imperator-bsdutils.deb \
        /tmp/imperator-libblkid1.deb \
        /tmp/imperator-libmount1.deb \
        /tmp/imperator-libsmartcols1.deb \
        /tmp/imperator-libuuid1.deb \
        /tmp/imperator-mount.deb \
        /tmp/imperator-util-linux.deb \
        /tmp/imperator-util-linux-extra.deb /var/log/dpkg.log /var/log/alternatives.log /var/cache/ldconfig/aux-cache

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
