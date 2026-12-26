# syntax=docker/dockerfile:1.7@sha256:a57df69d0ea827fb7266491f2813635de6f17269be881f696fbfdf2d83dda33e

FROM flyway/flyway:13.7.0@sha256:e613cab576abcaf09d64b652fbd5e6fd6df9057e0933a35d508e793caf91352a

# CVE-2026-150246: patch only the installed Ubuntu Noble shadow packages.
ADD --checksum=sha256:6b746d6b5a1181d3b966edcaa7c7fa7cdeda5049153ba6f41cfeedae973616b0 \
    https://security.ubuntu.com/ubuntu/pool/main/s/shadow/login_4.13+dfsg1-4ubuntu3.4_amd64.deb \
    /tmp/imperator-login.deb
ADD --checksum=sha256:58a25490f051a4e0d40407d908d619c60c0dfecf23fa6bc1fb8af3c93227a892 \
    https://security.ubuntu.com/ubuntu/pool/main/s/shadow/passwd_4.13+dfsg1-4ubuntu3.4_amd64.deb \
    /tmp/imperator-passwd.deb
RUN DEBIAN_FRONTEND=noninteractive dpkg --install /tmp/imperator-login.deb /tmp/imperator-passwd.deb \
    && test "$(dpkg-query --showformat='${Version}' --show login)" = "1:4.13+dfsg1-4ubuntu3.4" \
    && test "$(dpkg-query --showformat='${Version}' --show passwd)" = "1:4.13+dfsg1-4ubuntu3.4" \
    && test -z "$(dpkg --audit)" \
    && rm -f /tmp/imperator-login.deb /tmp/imperator-passwd.deb /var/log/dpkg.log

# CVE-2026-136270: owner-authorized patch of these three installed glibc packages only.
ADD --checksum=sha256:e6fe66bfd5bbb40043020611458689937464965f928832128bb952deb6c4e37f \
    https://mirror.ucu.ac.ug/ubuntu/pool/main/g/glibc/libc6_2.39-0ubuntu8.13_amd64.deb \
    /tmp/imperator-libc6.deb
ADD --checksum=sha256:12b06e00f91375635149b5f6a20da4bb85da6f916a57128dbb429653764fb18b \
    https://mirror.ucu.ac.ug/ubuntu/pool/main/g/glibc/libc-bin_2.39-0ubuntu8.13_amd64.deb \
    /tmp/imperator-libc-bin.deb
ADD --checksum=sha256:235236bc5c63de7e79a1ae940a808b3e3418ea631fb9ecbe8dab7358965e64aa \
    https://mirror.ucu.ac.ug/ubuntu/pool/main/g/glibc/locales_2.39-0ubuntu8.13_all.deb \
    /tmp/imperator-locales.deb

RUN DEBIAN_FRONTEND=noninteractive dpkg --install \
        /tmp/imperator-libc6.deb /tmp/imperator-libc-bin.deb /tmp/imperator-locales.deb \
    && test "$(dpkg-query --showformat='${Version}' --show libc6)" = "2.39-0ubuntu8.13" \
    && test "$(dpkg-query --showformat='${Version}' --show libc-bin)" = "2.39-0ubuntu8.13" \
    && test "$(dpkg-query --showformat='${Version}' --show locales)" = "2.39-0ubuntu8.13" \
    && test -z "$(dpkg --audit)" \
    && rm -f /tmp/imperator-libc6.deb /tmp/imperator-libc-bin.deb /tmp/imperator-locales.deb \
        /var/log/dpkg.log /var/cache/ldconfig/aux-cache

# CVE-2026-111497: patch only the installed Brotli runtime library.
ADD --checksum=sha256:70b188a86d81f30d7510aab30e25d638ed5037dded6691af1533952b71ac61de \
    https://security.ubuntu.com/ubuntu/pool/main/b/brotli/libbrotli1_1.1.0-2ubuntu0.1_amd64.deb \
    /tmp/imperator-libbrotli1.deb

# Scoped security patch; keep the pinned Flyway base unchanged.
ADD --checksum=sha256:219f43b1cd836a4da550938db5fda93160d269d39a4edcf1f1ce698a470db797 \
    https://mirror.ucu.ac.ug/ubuntu/pool/main/o/openssl/libssl3t64_3.0.13-0ubuntu3.16_amd64.deb \
    /tmp/imperator-libssl3t64.deb
ADD --checksum=sha256:675b84971ffd4467707008c25ef7520f90ea7c23ef27b7a76b0dccf1d7c4dc3f \
    https://mirror.ucu.ac.ug/ubuntu/pool/main/o/openssl/openssl_3.0.13-0ubuntu3.16_amd64.deb \
    /tmp/imperator-openssl.deb
ADD --checksum=sha256:8a501126a385b25841915d839508f8a66e2a0dbc8a6709d055ef3b3e852b094c \
    https://repo.maven.apache.org/maven2/com/fasterxml/jackson/core/jackson-core/2.22.3/jackson-core-2.22.3.jar \
    /flyway/lib/jackson-core-2.22.3.jar
ADD --checksum=sha256:556db5439e206114346043f68d200497dc96a0bca62a360a81784092ebd0e0a9 \
    https://repo.maven.apache.org/maven2/com/fasterxml/jackson/core/jackson-databind/2.22.3/jackson-databind-2.22.3.jar \
    /flyway/lib/jackson-databind-2.22.3.jar
ADD --checksum=sha256:7608c367fd8a92666d28711519599543c180298259963184ce04d2947a8f71e7 \
    https://repo.maven.apache.org/maven2/tools/jackson/core/jackson-core/3.1.7/jackson-core-3.1.7.jar \
    /flyway/lib/jackson-core-3.1.7.jar
ADD --checksum=sha256:48c781de87e2016e1f0d973748a27130f11643e7ac080173f40e2d9669d84be3 \
    https://repo.maven.apache.org/maven2/tools/jackson/core/jackson-databind/3.1.7/jackson-databind-3.1.7.jar \
    /flyway/lib/jackson-databind-3.1.7.jar

# CVE-2026-109518: update only APT and its matching runtime library.
ADD --checksum=sha256:ad2ea7f107f250ba88b0bfdba31812a341e3247589647aa2b03b9dc4e8abf8ed \
    https://security.ubuntu.com/ubuntu/pool/main/a/apt/apt_2.8.4ubuntu0.1_amd64.deb \
    /tmp/imperator-apt.deb
ADD --checksum=sha256:a50f3e68a793f90b05f44a4b5f2f59f3ec7687e39b5d8bbd1da44c84671fa3d6 \
    https://security.ubuntu.com/ubuntu/pool/main/a/apt/libapt-pkg6.0t64_2.8.4ubuntu0.1_amd64.deb \
    /tmp/imperator-libapt-pkg6.0t64.deb

RUN dpkg --install /tmp/imperator-apt.deb /tmp/imperator-libapt-pkg6.0t64.deb \
    && test "$(dpkg-query --showformat='${Version}' --show apt)" = "2.8.4ubuntu0.1" \
    && test "$(dpkg-query --showformat='${Version}' --show libapt-pkg6.0t64)" = "2.8.4ubuntu0.1" \
    && rm -f /tmp/imperator-apt.deb /tmp/imperator-libapt-pkg6.0t64.deb /var/log/dpkg.log

ARG VCS_REF

LABEL org.opencontainers.image.title="IMPERATOR Database Migration" \
      org.opencontainers.image.description="One-shot Flyway migration task for the IMPERATOR AWS pilot" \
      org.opencontainers.image.source="https://github.com/Dmillan-dev/ImperatorProyect" \
      org.opencontainers.image.revision="${VCS_REF}" \
      org.opencontainers.image.version="13.7.0-postgresql"

COPY database/migrations/ /flyway/sql/
COPY infra/docker/flyway/entrypoint.sh /opt/imperator/entrypoint.sh

USER root
# Remove only unused drivers containing the affected shaded Jackson copies.
RUN chmod 0644 /flyway/lib/jackson-core-2.22.3.jar /flyway/lib/jackson-databind-2.22.3.jar \
        /flyway/lib/jackson-core-3.1.7.jar /flyway/lib/jackson-databind-3.1.7.jar \
    && dpkg --install /tmp/imperator-libbrotli1.deb /tmp/imperator-libssl3t64.deb /tmp/imperator-openssl.deb \
    && test "$(dpkg-query --showformat='${Version}' --show libbrotli1)" = "1.1.0-2ubuntu0.1" \
    && rm -f /tmp/imperator-libbrotli1.deb /tmp/imperator-libssl3t64.deb /tmp/imperator-openssl.deb /var/log/dpkg.log \
    && rm -rf /flyway/drivers/aws /flyway/drivers/couchbase /flyway/drivers/gcp \
    && test ! -e /flyway/drivers/gcp \
    && rm -f /flyway/lib/jackson-core-2.22.2.jar /flyway/lib/jackson-databind-2.22.2.jar \
        /flyway/lib/jackson-core-3.1.6.jar /flyway/lib/jackson-databind-3.1.6.jar
RUN rm -f \
      /flyway/drivers/databricks-jdbc-*.jar \
      /flyway/drivers/mssql-jdbc-*.jar \
    && test -z "$(find /flyway/drivers -maxdepth 1 -type f \( -name 'databricks-jdbc-*.jar' -o -name 'mssql-jdbc-*.jar' \) -print -quit)" \
    && test "$(find /flyway/drivers -maxdepth 1 -type f -name 'postgresql-*.jar' | wc -l)" -eq 1 \
    && /flyway/flyway -v \
    && chmod 0555 /opt/imperator/entrypoint.sh \
    && chmod -R a-w /flyway/sql
# ECS/Fargate copies these directory permissions into its task-scoped volume.
RUN chown 10001:10001 /tmp && chmod 0700 /tmp
VOLUME ["/tmp"]

USER 10001:10001

ENTRYPOINT ["/opt/imperator/entrypoint.sh"]
CMD ["migrate"]
