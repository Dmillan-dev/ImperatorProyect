# syntax=docker/dockerfile:1.7@sha256:a57df69d0ea827fb7266491f2813635de6f17269be881f696fbfdf2d83dda33e

FROM golang:1.26.10-bookworm@sha256:632dff7351799a5a9954a48dc06670ade72ee44e8c351cdc0e5a57af2fea21af AS gosu-build

WORKDIR /build/gosu

ADD --checksum=sha256:33d7537d588ea49458b9509bcf4554bdf5ceacc66da71e5caa1058ea3b689c3b \
    https://github.com/tianon/gosu/archive/6456aaa0f3c854d199d0f037f068eb97515b7513.tar.gz \
    /tmp/gosu-source.tar.gz

RUN tar --extract \
        --gzip \
        --file /tmp/gosu-source.tar.gz \
        --strip-components 1 \
    && rm /tmp/gosu-source.tar.gz \
    && test -f LICENSE \
    && CGO_ENABLED=0 GOOS=linux GOARCH=amd64 \
       go build \
         -trimpath \
         -buildvcs=false \
         -ldflags='-s -w -buildid=' \
         -o /out/gosu \
         . \
    && /out/gosu --version \
    && /out/gosu nobody true

FROM postgres:18.6-bookworm@sha256:1c59e2c3c818eaa0f0628f695b36e7c9e362d6b219b36a54a32df645cbd7e1af

ARG VCS_REF

ADD --checksum=sha256:d2f7edfcc7689b9e0761c2742cc824ac86a20768bc5e8057818dc6875291fe76 \
    https://security.debian.org/debian-security/pool/updates/main/p/pcre2/libpcre2-8-0_10.42-1+deb12u2_amd64.deb \
    /tmp/libpcre2-8-0.deb

ADD --checksum=sha256:d7d1943aec9597629bf73075efcc5ef6dc9bda96d78e80d843156ecd448478b8 \
    https://security.debian.org/debian-security/pool/updates/main/p/perl/perl-base_5.36.0-7+deb12u4_amd64.deb \
    /tmp/imperator-perl-base.deb

ADD --checksum=sha256:67e7a883c5d835939638f89a750799282df243ac1446281aa92ef9e19300940b \
    https://security.debian.org/debian-security/pool/updates/main/p/perl/perl_5.36.0-7+deb12u4_amd64.deb \
    /tmp/imperator-perl.deb

ADD --checksum=sha256:ed8480b621ad574c25aea30d36194d0133ea74093756ecbe3dff157d0510ef7f \
    https://security.debian.org/debian-security/pool/updates/main/p/perl/libperl5.36_5.36.0-7+deb12u4_amd64.deb \
    /tmp/imperator-libperl5.36.deb

ADD --checksum=sha256:3ed38ffa8320e9bf7597cefa01b6a6ace4a08ccc77cdfd15ef7d8b711dea7166 \
    https://security.debian.org/debian-security/pool/updates/main/p/perl/perl-modules-5.36_5.36.0-7+deb12u4_all.deb \
    /tmp/imperator-perl-modules-5.36.deb

ADD --checksum=sha256:cb4784740daa9b3b0eaea2b444bbefa686794afbbf3d678d238c1fd9875f2efd \
    https://security.debian.org/debian-security/pool/updates/main/o/openssl/libssl3_3.0.22-1~deb12u2_amd64.deb \
    /tmp/imperator-libssl3.deb

ADD --checksum=sha256:5cdf0b735b1c8a96ae0bf83ed328c83c2170f8320dedb035e98705b60b2d0cfe \
    https://security.debian.org/debian-security/pool/updates/main/o/openssl/openssl_3.0.22-1~deb12u2_amd64.deb \
    /tmp/imperator-openssl.deb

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
    && rm -f /tmp/imperator-apt.deb /tmp/imperator-libapt-pkg6.0.deb \
        /var/log/dpkg.log /var/cache/ldconfig/aux-cache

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
ADD --checksum=sha256:59fd093988b4b7f17cb10329ce6dd080ace367cd3b7928d6145012cb7fc3a334 \
    https://security.debian.org/debian-security/pool/updates/main/libz/libzstd/zstd_1.5.4+dfsg2-5+deb12u1_amd64.deb \
    /tmp/imperator-zstd.deb
ADD --checksum=sha256:ad9f1ea0537a32c9eaecc619563a9db596a5dee33afce8393b1083f22d301e1d \
    https://security.debian.org/debian-security/pool/updates/main/z/zlib/zlib1g_1.2.13.dfsg-1+deb12u1_amd64.deb \
    /tmp/imperator-zlib1g.deb

RUN DEBIAN_FRONTEND=noninteractive dpkg --install \
        /tmp/imperator-libpam0g.deb /tmp/imperator-libpam-modules-bin.deb \
    && DEBIAN_FRONTEND=noninteractive dpkg --install \
        /tmp/imperator-libpam-modules.deb \
        /tmp/imperator-libpam-runtime.deb \
        /tmp/imperator-libzstd1.deb \
        /tmp/imperator-zstd.deb \
        /tmp/imperator-zlib1g.deb \
    && test "$(dpkg-query --showformat='${Version}' --show libpam0g)" = "1.5.2-6+deb12u3" \
    && test "$(dpkg-query --showformat='${Version}' --show libpam-modules-bin)" = "1.5.2-6+deb12u3" \
    && test "$(dpkg-query --showformat='${Version}' --show libpam-modules)" = "1.5.2-6+deb12u3" \
    && test "$(dpkg-query --showformat='${Version}' --show libpam-runtime)" = "1.5.2-6+deb12u3" \
    && test "$(dpkg-query --showformat='${Version}' --show libzstd1)" = "1.5.4+dfsg2-5+deb12u1" \
    && test "$(dpkg-query --showformat='${Version}' --show zstd)" = "1.5.4+dfsg2-5+deb12u1" \
    && test "$(dpkg-query --showformat='${Version}' --show zlib1g)" = "1:1.2.13.dfsg-1+deb12u1" \
    && rm -f \
        /tmp/imperator-libpam0g.deb \
        /tmp/imperator-libpam-modules-bin.deb \
        /tmp/imperator-libpam-modules.deb \
        /tmp/imperator-libpam-runtime.deb \
        /tmp/imperator-libzstd1.deb \
        /tmp/imperator-zstd.deb \
        /tmp/imperator-zlib1g.deb \
        /var/log/dpkg.log /var/cache/ldconfig/aux-cache

LABEL org.opencontainers.image.title="IMPERATOR PostgreSQL Runtime" \
      org.opencontainers.image.description="PostgreSQL 18.6 with rebuilt gosu and a pinned Debian security patch" \
      org.opencontainers.image.source="https://github.com/Dmillan-dev/ImperatorProyect" \
      org.opencontainers.image.revision="${VCS_REF}" \
      org.opencontainers.image.version="18.6-gosu1.19-go1.26.10-pcre2deb12u2-perldeb12u4-openssldeb12u2-apt2.6.2-pamdeb12u3-zstddeb12u1-zlibdeb12u1" \
      org.opencontainers.image.base.name="postgres:18.6-bookworm" \
      org.opencontainers.image.base.digest="sha256:1c59e2c3c818eaa0f0628f695b36e7c9e362d6b219b36a54a32df645cbd7e1af" \
      org.opencontainers.image.licenses="PostgreSQL AND Apache-2.0"

COPY --from=gosu-build /out/gosu /usr/local/bin/gosu
COPY --from=gosu-build /build/gosu/LICENSE /usr/local/share/licenses/gosu/LICENSE
COPY --chown=999:999 provision-app-role.sh /opt/imperator/provision-app-role.sh

RUN dpkg --install /tmp/imperator-libssl3.deb /tmp/imperator-openssl.deb /tmp/libpcre2-8-0.deb /tmp/imperator-perl-base.deb /tmp/imperator-perl.deb /tmp/imperator-libperl5.36.deb /tmp/imperator-perl-modules-5.36.deb \
    && rm -f \
        /tmp/imperator-libssl3.deb /tmp/imperator-openssl.deb \
        /tmp/libpcre2-8-0.deb \
        /tmp/imperator-perl-base.deb /tmp/imperator-perl.deb /tmp/imperator-libperl5.36.deb /tmp/imperator-perl-modules-5.36.deb \
        /var/cache/ldconfig/aux-cache \
        /var/log/dpkg.log \
    && chmod 0755 /usr/local/bin/gosu \
    && chmod 0555 /opt/imperator/provision-app-role.sh \
    && chmod 0444 /usr/local/share/licenses/gosu/LICENSE \
    && gosu --version \
    && gosu nobody true \
    && postgres --version

# ECS/Fargate copies these directory permissions into its task-scoped volume.
RUN chown 999:999 /tmp && chmod 0700 /tmp
VOLUME ["/tmp"]

USER 999:999
