"""One isolated synthetic rehearsal using retained images; never builds/pulls or calls AWS."""
from pathlib import Path
import argparse
import base64
import datetime as dt
import json
import os
import shutil
import subprocess
import sys
import time
import urllib.request
import uuid

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
from operations import DEFAULT_DECISION, IMAGES, decision_gate, image_gate, known_security_gate, load, scan_offline


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--decision", type=Path, default=DEFAULT_DECISION)
    parser.add_argument("--port", type=int, default=3108)
    args = parser.parse_args(argv)
    images = load(IMAGES)
    errors = decision_gate(load(args.decision), images) + known_security_gate(images)
    if errors:
        print("STOP: " + "; ".join(errors), file=sys.stderr)
        return 2
    _, errors = image_gate(images)
    if errors:
        raise RuntimeError("; ".join(errors))
    if not 1024 <= args.port <= 65535:
        raise RuntimeError("Choose a loopback port between1024 and65535")
    if subprocess.check_output(["git", "status", "--porcelain=v1"], cwd=ROOT).strip():
        raise RuntimeError("Run the rehearsal from a clean reviewed checkout")
    if not (ROOT / "frontend/node_modules/playwright/index.mjs").is_file():
        raise RuntimeError("Install cached frontend tools first: npm ci --offline --ignore-scripts --no-audit")
    node = shutil.which("node")
    if not node or not subprocess.check_output([node, "--version"], text=True).startswith("v24."):
        raise RuntimeError("Node24 must already be installed locally")
    scan_offline(images, ROOT / "build/offline-operations")
    require(not decision_gate(load(args.decision), images) and not known_security_gate(images), "R-20/security gate no longer satisfied after scanning")
    from cryptography import x509
    from cryptography.hazmat.primitives import hashes, serialization
    from cryptography.hazmat.primitives.asymmetric import padding, rsa
    from cryptography.x509.oid import NameOID
    stamp = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%d-%H%M%S")
    project = "imperator-local-" + stamp
    output = ROOT / "build" / project
    private = output / "private"
    if output.exists():
        raise RuntimeError("Rehearsal output already exists; choose a fresh run")
    if subprocess.check_output(["docker", "ps", "--all", "--filter", "label=com.docker.compose.project=" + project, "--format", "{{.ID}}"] ).strip():
        raise RuntimeError("Project containers already exist")
    if subprocess.check_output(["docker", "volume", "ls", "--filter", "name=" + project, "--format", "{{.Name}}"] ).strip():
        raise RuntimeError("Project volume already exists; never reset an existing database")
    private.mkdir(parents=True)
    if os.name == "nt":
        import csv
        account = next(csv.reader([subprocess.check_output(["whoami", "/user", "/fo", "csv", "/nh"], text=True).strip()]))
        acl = subprocess.run(["icacls", str(private), "/inheritance:r", "/grant:r", "*"+account[1]+":(OI)(CI)F", "*S-1-5-18:(OI)(CI)F"], capture_output=True)
        if acl.returncode:
            raise RuntimeError("Cannot protect the private local fixture directory")
    else:
        private.chmod(0o700)
    image_map = {i["component"].removeprefix("candidate-"): i["id"] for i in images}
    fixture_id = None
    fixture_process = None
    fixture_log = None
    compose_created = False
    command = []
    report = {"syntheticOnly": True, "awsOperations": False, "buildOrPull": False,
              "productSourceSha": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip(),
              "project": project, "startedUtc": dt.datetime.now(dt.timezone.utc).isoformat()}
    def run(arguments, log, timeout=360):
        with (output / log).open("wb") as stream:
            result = subprocess.run(arguments, cwd=ROOT, stdout=stream, stderr=subprocess.STDOUT, timeout=timeout)
        if result.returncode:
            raise RuntimeError(log + " failed; inspect local log")
    def b64(data):
        return base64.urlsafe_b64encode(data).decode().rstrip("=")
    try:
        import secrets
        key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
        tls_private_key = key.private_bytes(serialization.Encoding.PEM, serialization.PrivateFormat.PKCS8, serialization.NoEncryption()).decode("ascii")
        now = dt.datetime.now(dt.timezone.utc)
        name = x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, "tfg-jwks")])
        cert = x509.CertificateBuilder().subject_name(name).issuer_name(name).public_key(key.public_key()).serial_number(x509.random_serial_number()).not_valid_before(now-dt.timedelta(minutes=5)).not_valid_after(now+dt.timedelta(days=1)).add_extension(x509.SubjectAlternativeName([x509.DNSName("tfg-jwks")]), critical=False).sign(key, hashes.SHA256())
        (private / "fixture.crt").write_bytes(cert.public_bytes(serialization.Encoding.PEM))
        public = key.public_key().public_numbers()
        jwk = {"kty": "RSA", "use": "sig", "alg": "RS256", "kid": "tfg-local-only", "n": b64(public.n.to_bytes((public.n.bit_length()+7)//8, "big")), "e": b64(public.e.to_bytes((public.e.bit_length()+7)//8, "big"))}
        fixture_program = 'import https from "node:https";let input="";for await(const chunk of process.stdin)input+=chunk;const cfg=JSON.parse(input);input="";https.createServer({key:cfg.key,cert:cfg.cert},(q,s)=>{if(q.url!=="/jwks"){s.writeHead(404);s.end();return;}s.writeHead(200,{"content-type":"application/json"});s.end(JSON.stringify(cfg.jwks));}).listen(8443,"0.0.0.0");'
        for file in ["postgres-owner-password", "postgres-app-password"]:
            descriptor = os.open(private / file, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
            with os.fdopen(descriptor, "w", encoding="utf-8") as secret_file:
                secret_file.write(secrets.token_urlsafe(36))
        # Public-certificate-only truststore: changeit is not a credential/private key.
        run(["docker", "run", "--rm", "--pull", "never", "--network", "none", "--read-only", "--cap-drop", "ALL", "--security-opt", "no-new-privileges", "--user", "0:0", "--mount", "type=bind,source="+private.as_posix()+",target=/fixture", "--entrypoint", "keytool", image_map["backend"], "-importcert", "-noprompt", "-alias", "tfg-local-only", "-file", "/fixture/fixture.crt", "-keystore", "/fixture/truststore.p12", "-storetype", "PKCS12", "-storepass", "changeit"], "truststore.log")
        environment = ["IMPERATOR_IMAGE_TAG=local-existing-only", "IMPERATOR_HTTP_PORT="+str(args.port), "IMPERATOR_JWT_ISSUER_URI=https://tfg-jwks:8443", "IMPERATOR_JWT_JWK_SET_URI=https://tfg-jwks:8443/jwks"]
        (output / "runtime.env").write_text("\n".join(environment)+"\n", encoding="utf-8")
        mapping = {"backend": "backend", "frontend": "frontend", "postgres": "postgres", "postgres-permissions": "postgres", "flyway-migrate": "migration", "flyway-validate": "migration"}
        override = {"services": {s: {"image": image_map[c], "pull_policy": "never"} for s, c in mapping.items()},
                    "secrets": {n: {"file": (private/n).as_posix()} for n in ["postgres-owner-password", "postgres-app-password"]},
                    "networks": {"provider-egress": {"internal": True}}}
        override["services"]["backend"].update({"environment": {"JAVA_TOOL_OPTIONS": "-XX:MaxRAMPercentage=75.0 -Djava.io.tmpdir=/tmp -Djavax.net.ssl.trustStore=/opt/imperator/tfg-truststore.p12 -Djavax.net.ssl.trustStorePassword=changeit"}, "volumes": [{"type": "bind", "source": (private/"truststore.p12").as_posix(), "target": "/opt/imperator/tfg-truststore.p12", "read_only": True}]})
        (output / "exact-images.json").write_text(json.dumps(override, indent=2)+"\n", encoding="utf-8")
        command = ["docker", "compose", "--project-name", project, "--env-file", str(output/"runtime.env"), "-f", str(ROOT/"infra/docker/compose.yaml"), "-f", str(output/"exact-images.json")]
        config = json.loads(subprocess.check_output(command+["config", "--format", "json"], cwd=ROOT))
        for service, component in mapping.items():
            require(config["services"][service]["image"] == image_map[component], "Compose image binding differs: "+service)
        require(not config["services"]["postgres"].get("ports") and not config["services"]["backend"].get("ports"), "Database/backend ports must stay unpublished")
        require(all(p.get("host_ip")=="127.0.0.1" for p in config["services"]["frontend"]["ports"]), "Frontend must bind loopback only")
        for flag in ["IMPERATOR_AWS_ENABLED", "IMPERATOR_BEDROCK_ENABLED", "IMPERATOR_GITHUB_ENABLED"]:
            require(str(config["services"]["backend"]["environment"][flag]).lower() == "false", "Provider must remain disabled: "+flag)
        compose_created = True
        run(command+["create", "--no-build", "--pull", "never"], "create.log")
        fixture_log = (output/"fixture.log").open("wb")
        fixture_process = subprocess.Popen(["docker", "run", "--interactive", "--pull", "never", "--name", project+"-jwks", "--label", "imperator.local-rehearsal="+project, "--network", project+"_provider-egress", "--network-alias", "tfg-jwks", "--user", "1000:1000", "--read-only", "--cap-drop", "ALL", "--security-opt", "no-new-privileges", "--memory", "256m", "--pids-limit", "100", "--entrypoint", "node", image_map["frontend"], "-e", fixture_program], stdin=subprocess.PIPE, stdout=fixture_log, stderr=subprocess.STDOUT, creationflags=subprocess.CREATE_NO_WINDOW if os.name == "nt" else 0)
        fixture_payload = {"key": tls_private_key, "cert": cert.public_bytes(serialization.Encoding.PEM).decode("ascii"), "jwks": {"keys": [jwk]}}
        fixture_process.stdin.write(json.dumps(fixture_payload).encode("utf-8"))
        fixture_process.stdin.close()
        fixture_payload.clear()
        tls_private_key = ""
        for _ in range(30):
            inspect = subprocess.run(["docker", "inspect", "--format", "{{.Id}}", project+"-jwks"], capture_output=True, text=True)
            if inspect.returncode == 0:
                fixture_id = inspect.stdout.strip()
                break
            if fixture_process.poll() is not None:
                raise RuntimeError("Local JWKS fixture failed; inspect local fixture.log")
            time.sleep(0.5)
        if not fixture_id:
            raise RuntimeError("Local JWKS fixture did not appear")
        run(command+["up", "--detach", "--no-build", "--pull", "never", "--wait", "--wait-timeout", "240"], "start.log")
        def bindings():
            result = {}
            for service, component in mapping.items():
                cid = subprocess.check_output(command+["ps", "--all", "--quiet", service], cwd=ROOT, text=True).strip()
                obj = json.loads(subprocess.check_output(["docker", "inspect", cid]))[0]
                require(obj["Image"] == image_map[component], "Runtime image differs: "+service)
                result[service] = {"containerId": cid, "actualImage": obj["Image"], "state": obj["State"]["Status"], "exitCode": obj["State"]["ExitCode"]}
            return result
        before_bindings = bindings()
        identity = {"decisionId": str(uuid.uuid4()), "recommendationId": str(uuid.uuid4()), "actors": {role: str(uuid.uuid4()) for role in ["ADMIN", "PLATFORM_ENGINEER", "FINANCE", "AUDITOR"]}}
        def token(role):
            current = int(time.time())
            message = b64(json.dumps({"alg": "RS256", "kid": "tfg-local-only", "typ": "JWT"}, separators=(",", ":")).encode())+"."+b64(json.dumps({"iss": "https://tfg-jwks:8443", "aud": ["imperator-api"], "sub": identity["actors"][role], "imperator_role": role, "iat": current, "nbf": current-5, "exp": current+1200}, separators=(",", ":")).encode())
            return message+"."+b64(key.sign(message.encode(), padding.PKCS1v15(), hashes.SHA256()))
        origin = "http://127.0.0.1:"+str(args.port)
        payload = {**identity, "origin": origin, "outputDirectory": str(output.relative_to(ROOT)/"capture"), "replay": False, "tokens": {role: token(role) for role in identity["actors"]}}
        with (output/"capture.log").open("w", encoding="utf-8") as log:
            capture = subprocess.run([node, "scripts/tfg/capture-docker-demo.mjs"], cwd=ROOT, input=json.dumps(payload), text=True, encoding="utf-8", stdout=log, stderr=subprocess.STDOUT, timeout=360)
        if capture.returncode:
            raise RuntimeError("Real-service browser capture failed; inspect local log")
        payload.clear()
        def read(route):
            request = urllib.request.Request(origin+route, headers={"Authorization": "Bearer "+token("AUDITOR")})
            with urllib.request.urlopen(request, timeout=30) as response:
                require(response.status == 200, "Read did not return HTTP200")
                return json.load(response)
        value_route = "/api/v1/business-value?decisionId="+identity["decisionId"]
        ledger_route = "/api/v1/decisions/"+identity["decisionId"]+"/ledger?sort=occurredAt&direction=ASC"
        value, ledger = read(value_route), read(ledger_route)
        run(command+["up", "--detach", "--no-build", "--pull", "never", "--force-recreate", "--wait", "--wait-timeout", "240", "postgres", "backend", "frontend"], "recreate.log")
        after_bindings = bindings()
        require(value == read(value_route) and ledger == read(ledger_route) and ledger["totalItems"] == 3, "Persistence changed after recreation")
        require(all(before_bindings[s]["containerId"] != after_bindings[s]["containerId"] for s in ["postgres", "backend", "frontend"]), "Containers were not replaced")
        query = "SELECT version, success FROM flyway_schema_history ORDER BY installed_rank; SELECT 'evidence',count(*) FROM evidence; SELECT 'ledger',count(*) FROM ledger_entries; SELECT tablename,has_table_privilege('imperator_app','public.'||tablename,'SELECT'),has_table_privilege('imperator_app','public.'||tablename,'INSERT'),has_table_privilege('imperator_app','public.'||tablename,'UPDATE'),has_table_privilege('imperator_app','public.'||tablename,'DELETE') FROM pg_tables WHERE schemaname='public' AND tablename IN ('ledger_entries','recommendation_explanations','recommendation_explanation_evidence','recommendation_explanation_assumptions') ORDER BY tablename;"
        sql = subprocess.check_output(["docker", "exec", after_bindings["postgres"]["containerId"], "psql", "-U", "imperator_owner", "-d", "imperator", "-Atc", query], text=True)
        require("evidence|30" in sql and "ledger|3" in sql and all(str(v)+"|t" in sql for v in [1, 2, 3]), "Database/Flyway counts differ")
        for table in ["ledger_entries", "recommendation_explanations", "recommendation_explanation_evidence", "recommendation_explanation_assumptions"]:
            require(table+"|t|t|f|f" in sql, "Append-only permissions differ: "+table)
        def probe(route):
            message = "GET "+route+" HTTP/1.1\r\nHost: localhost\r\nConnection: close\r\n\r\n"
            shell = "exec 3<>/dev/tcp/127.0.0.1/8080; printf '%b' '"+message+"' >&3; head -n 1 <&3"
            response = subprocess.check_output(["docker", "exec", "--user", "10001:10001", after_bindings["backend"]["containerId"], "timeout", "12", "bash", "-ec", shell], text=True)
            return int(response.split()[1])
        def wait(route, expected):
            for _ in range(90):
                try:
                    if probe(route) == expected:
                        return expected
                except (subprocess.CalledProcessError, IndexError):
                    pass
                time.sleep(1)
            raise RuntimeError(route+" did not reach "+str(expected))
        recovery = {"healthy": {"readyz": wait("/readyz", 200), "livez": wait("/livez", 200)}}
        try:
            run(command+["stop", "postgres"], "postgres-stop.log", 90)
            recovery["databaseStopped"] = {"readyz": wait("/readyz", 503), "livez": wait("/livez", 200)}
        finally:
            run(command+["start", "postgres"], "postgres-start.log", 90)
        recovery["recovered"] = {"readyz": wait("/readyz", 200), "livez": wait("/livez", 200)}
        require(value == read(value_route) and ledger == read(ledger_route), "Data changed after recovery")
        report.update(result="PASS", images=after_bindings, imageIdsVerified=True, identity=identity, databaseChecks=sql.splitlines(), unchangedValueAfterRecreation=True, unchangedLedgerAfterRecreation=True, recovery=recovery, humanDefense=False)

    finally:
        cleanup_errors = []
        def cleanup(arguments, filename):
            try:
                run(arguments, filename, 120)
            except (RuntimeError, OSError, subprocess.SubprocessError) as error:
                cleanup_errors.append(str(error))
        if fixture_process and not fixture_id:
            # Recover only a container bearing this fresh run's ownership label.
            found = subprocess.run(["docker", "ps", "--all", "--no-trunc", "--filter", "label=imperator.local-rehearsal="+project, "--format", "{{.ID}}"], capture_output=True, text=True)
            if found.returncode:
                cleanup_errors.append("Cannot inspect owned fixture during cleanup")
            elif len(found.stdout.splitlines()) == 1:
                fixture_id = found.stdout.strip()
        if fixture_id:
            cleanup(["docker", "stop", "--time", "10", fixture_id], "fixture-stop.log")
            cleanup(["docker", "rm", fixture_id], "fixture-remove.log")
        if fixture_process:
            try:
                fixture_process.wait(timeout=15)
            except subprocess.TimeoutExpired:
                cleanup_errors.append("Local fixture client did not exit; inspect the recorded project")
        if fixture_log:
            fixture_log.close()
        if compose_created:
            cleanup(command+["down", "--timeout", "15"], "cleanup.log")
        if not cleanup_errors:
            for file in ["fixture.key", "fixture.crt", "jwks.json", "jwks.mjs", "truststore.p12", "postgres-owner-password", "postgres-app-password"]:
                target = private / file
                if target.is_file() and not target.is_symlink():
                    target.unlink()
        report.update(finishedUtc=dt.datetime.now(dt.timezone.utc).isoformat(), runtimeStopped=not cleanup_errors, privateMaterialRemoved=not cleanup_errors, volumesDeleted=False, cleanupErrors=cleanup_errors)
        if cleanup_errors:
            report["result"] = "STOP / CLEANUP REQUIRED"
        report.setdefault("result", "STOP / REHEARSAL INCOMPLETE")
        (output/"rehearsal.json").write_text(json.dumps(report, indent=2)+"\n", encoding="utf-8")
        if cleanup_errors:
            raise RuntimeError("Cleanup incomplete; inspect rehearsal.json and stop only the recorded local project")
    print("PASS: real API/UI, four roles, FlywayV1-V3, persistence and recovery; temporary runtime stopped")
    print("Report:", output/"rehearsal.json")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (RuntimeError, OSError, ValueError, AssertionError, subprocess.SubprocessError) as error:
        print("STOP:", str(error), file=sys.stderr)
        sys.exit(1)
