#!/usr/bin/env python3
"""Export Survey Solutions data through the REST v2 API (standard library only).

Set SUSO_SERVER (https://...), SUSO_USER, SUSO_PASSWORD (an API user).
Example: python suso_export.py --questionnaire 'GUID$1' --type STATA
"""
import argparse, base64, json, os, shutil, sys, time
import urllib.error, urllib.request


class NoAuthOnRedirect(urllib.request.HTTPRedirectHandler):
    """Do not forward credentials when the file is served from another address."""
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        new = super().redirect_request(req, fp, code, msg, headers, newurl)
        if new is not None:
            new.remove_header("Authorization")
        return new


OPENER = urllib.request.build_opener(NoAuthOnRedirect)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--questionnaire", required=True, help="GUID$version")
    p.add_argument("--workspace", default="primary")
    p.add_argument("--type", default="Tabular",
                   choices=["Tabular", "STATA", "SPSS", "Binary", "DDI", "Paradata"])
    p.add_argument("--status", default="All")
    p.add_argument("--out", default="suso_export.zip")
    p.add_argument("--wait-minutes", type=int, default=60)
    a = p.parse_args()

    try:
        server = os.environ["SUSO_SERVER"].rstrip("/")
        cred = f'{os.environ["SUSO_USER"]}:{os.environ["SUSO_PASSWORD"]}'
    except KeyError as e:
        sys.exit(f"Missing environment variable {e}")
    local = server.startswith(("http://localhost", "http://127.0.0.1"))
    if not (server.startswith("https://") or local):
        sys.exit("SUSO_SERVER must start with https://")
    auth = "Basic " + base64.b64encode(cred.encode()).decode()
    base = f"{server}/{a.workspace}/api/v2/export"

    def call(url, body=None):
        headers = {"Authorization": auth, "Content-Type": "application/json"}
        data = None if body is None else json.dumps(body).encode()
        try:
            return OPENER.open(urllib.request.Request(url, data, headers), timeout=120)
        except urllib.error.HTTPError as e:
            sys.exit(f"HTTP {e.code} for {url}: {e.read().decode(errors='replace')[:500]}")

    with call(base, {"ExportType": a.type, "QuestionnaireId": a.questionnaire,
                     "InterviewStatus": a.status}) as r:
        job = json.load(r)["JobId"]
    print(f"Job {job} created")

    deadline = time.time() + a.wait_minutes * 60
    while True:
        with call(f"{base}/{job}") as r:
            info = json.load(r)
        state = info.get("ExportStatus")
        if state == "Completed" and info.get("HasExportFile", True):
            break
        if state in ("Fail", "Canceled"):
            sys.exit(f"Export ended with status {state}")
        if time.time() > deadline:
            sys.exit(f"Timed out; job {job} status is {state}")
        time.sleep(5)

    with call(f"{base}/{job}/file") as r, open(a.out, "wb") as f:
        shutil.copyfileobj(r, f)
    print(f"Saved {a.out}")


if __name__ == "__main__":
    main()
