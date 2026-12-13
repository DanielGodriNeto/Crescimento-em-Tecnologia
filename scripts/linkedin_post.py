"""Publicador oficial do LinkedIn via Posts API + OAuth 2.0 (stdlib apenas).

Credenciais e token ficam em `~/.linkedin_publisher.env` (fora de repositorios Git).

Uso:
  python scripts/linkedin_post.py auth
  python scripts/linkedin_post.py post --file posts/02-mockup-projeto-01-v03-sql-postgres.md --images a.png b.png
  python scripts/linkedin_post.py post --file posts/01-mockup-projeto-01-aws-rest-api.md --dry-run
"""

from __future__ import annotations

import argparse
from datetime import datetime, timedelta, timezone
from http.server import BaseHTTPRequestHandler, HTTPServer
import json
from pathlib import Path
import re
import secrets
import sys
import urllib.error
import urllib.parse
import urllib.request
import webbrowser

ENV_PATH = Path.home() / ".linkedin_publisher.env"
REDIRECT_URI = "http://localhost:8765/callback"
SCOPES = "openid profile w_member_social"
DEFAULT_API_VERSION = "202610"

IMAGE_EXTS = {".png", ".jpg", ".jpeg", ".gif"}
PDF_EXTS = {".pdf"}


def load_env(path: Path = ENV_PATH) -> dict[str, str]:
    """Lê variáveis KEY=VALUE de `~/.linkedin_publisher.env`."""
    data: dict[str, str] = {}
    if not path.exists():
        return data
    for raw in path.read_text(encoding="utf-8-sig").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, v = line.split("=", 1)
        data[k.strip()] = v.strip().strip('"').strip("'")
    return data


def save_env(updates: dict[str, str], path: Path = ENV_PATH) -> None:
    """Atualiza `~/.linkedin_publisher.env` preservando chaves existentes."""
    current = load_env(path)
    current.update({k: v for k, v in updates.items() if v is not None})
    lines = [f"{k}={v}" for k, v in current.items()]
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def http_json(
    url: str,
    method: str = "GET",
    headers: dict[str, str] | None = None,
    payload: dict[str, object] | None = None,
    form: dict[str, str] | None = None,
) -> tuple[int, dict[str, str], dict[str, object]]:
    """Executa requisição HTTP retornando `(status, headers_lower, json_body)`."""
    req_headers = dict(headers or {})
    body: bytes | None = None
    if payload is not None:
        body = json.dumps(payload).encode("utf-8")
        req_headers.setdefault("Content-Type", "application/json")
    elif form is not None:
        body = urllib.parse.urlencode(form).encode("utf-8")
        req_headers.setdefault("Content-Type", "application/x-www-form-urlencoded")

    req = urllib.request.Request(url, data=body, headers=req_headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            raw = resp.read().decode("utf-8", errors="replace")
            resp_headers = {k.lower(): v for k, v in resp.headers.items()}
            parsed = json.loads(raw) if raw.strip() else {}
            return resp.status, resp_headers, parsed
    except urllib.error.HTTPError as exc:
        err_body = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"HTTP {exc.code} em {url}: {err_body}") from exc


def http_upload_binary(url: str, file_path: Path, token: str) -> int:
    """Envia arquivo binário bruto via PUT para a uploadUrl do LinkedIn."""
    data = file_path.read_bytes()
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/octet-stream",
    }
    req = urllib.request.Request(url, data=data, headers=headers, method="PUT")
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            return int(resp.status)
    except urllib.error.HTTPError as exc:
        err_body = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"Falha no upload ({exc.code}) de {file_path.name}: {err_body}") from exc


def rest_headers(token: str, api_version: str) -> dict[str, str]:
    return {
        "Authorization": f"Bearer {token}",
        "Linkedin-Version": api_version,
        "X-Restli-Protocol-Version": "2.0.0",
    }


def extract_code_block(section_text: str) -> str:
    """Extrai o conteúdo do primeiro bloco ```text ... ``` ou ``` ... ```."""
    match = re.search(r"```(?:text)?\s*\r?\n(.*?)\r?\n```", section_text, re.S)
    if not match:
        return ""
    return match.group(1).strip()


def extract_post_sections(md_path: Path) -> tuple[str, str]:
    """Extrai `(legenda, primeiro_comentario)` de um arquivo de mockup/post."""
    text = md_path.read_text(encoding="utf-8")
    sections = re.split(r"(?m)^##\s+", text)
    caption = ""
    comment = ""
    for sec in sections:
        if sec.startswith("2.") or "Copy da Legenda" in sec.splitlines()[0]:
            caption = extract_code_block(sec)
        elif sec.startswith("3.") or "1º Comentário" in sec.splitlines()[0]:
            comment = extract_code_block(sec)
    if not caption:
        raise ValueError(f"Não encontrei bloco de legenda na seção '## 2.' em {md_path}")
    return caption, comment


def find_placeholders(text: str) -> list[str]:
    """Detecta placeholders entre colchetes como `[XX]`, `[LINK_...]`."""
    return sorted(set(re.findall(r"\[[A-Z0-9_À-Ú./\s-]{2,}\]", text)))


def wait_oauth_code(expected_state: str) -> str:
    """Sobe servidor local temporário em 127.0.0.1:8765 para capturar o callback OAuth."""
    captured: dict[str, str] = {}

    class CallbackHandler(BaseHTTPRequestHandler):
        def do_GET(self) -> None:  # noqa: N802
            parsed = urllib.parse.urlparse(self.path)
            if parsed.path != "/callback":
                self.send_response(404)
                self.end_headers()
                return
            qs = urllib.parse.parse_qs(parsed.query)
            code = (qs.get("code") or [""])[0]
            state = (qs.get("state") or [""])[0]
            err = (qs.get("error_description") or qs.get("error") or [""])[0]
            if not code and not err:
                self.send_response(400)
                self.end_headers()
                return
            captured["code"] = code
            captured["state"] = state
            captured["error"] = err

            msg = "Autorizacao concluida. Pode fechar esta aba e voltar ao terminal."
            if captured["error"]:
                msg = f"Erro OAuth: {captured['error']}"
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write(f"<html><body><h3>{msg}</h3></body></html>".encode("utf-8"))

        def log_message(self, format: str, *args: object) -> None:
            return

    server = HTTPServer(("127.0.0.1", 8765), CallbackHandler)
    try:
        while "code" not in captured and "error" not in captured:
            server.handle_request()
    finally:
        server.server_close()

    if captured.get("error"):
        raise RuntimeError(f"LinkedIn retornou erro OAuth: {captured['error']}")
    if captured.get("state") != expected_state:
        raise RuntimeError("Falha de validação CSRF (state OAuth divergente).")
    if not captured.get("code"):
        raise RuntimeError("Código OAuth ausente no callback.")
    return captured["code"]


def cmd_auth() -> int:
    """Executa fluxo OAuth 2.0 e grava access_token + person_urn em `~/.linkedin_publisher.env`."""
    env = load_env()
    client_id = env.get("LINKEDIN_CLIENT_ID", "").strip()
    client_secret = env.get("LINKEDIN_CLIENT_SECRET", "").strip()
    if not client_id or not client_secret:
        print(f"Erro: configure LINKEDIN_CLIENT_ID e LINKEDIN_CLIENT_SECRET em {ENV_PATH}", file=sys.stderr)
        return 1

    state = secrets.token_urlsafe(24)
    params = urllib.parse.urlencode(
        {
            "response_type": "code",
            "client_id": client_id,
            "redirect_uri": REDIRECT_URI,
            "state": state,
            "scope": SCOPES,
        }
    )
    auth_url = f"https://www.linkedin.com/oauth/v2/authorization?{params}"
    print("Abrindo navegador para autorizar o app no LinkedIn...", flush=True)
    print(f"URL de autorizacao: {auth_url}", flush=True)
    webbrowser.open(auth_url)
    code = wait_oauth_code(state)

    _, _, tok_resp = http_json(
        "https://www.linkedin.com/oauth/v2/accessToken",
        method="POST",
        form={
            "grant_type": "authorization_code",
            "code": code,
            "client_id": client_id,
            "client_secret": client_secret,
            "redirect_uri": REDIRECT_URI,
        },
    )
    access_token = str(tok_resp.get("access_token", ""))
    expires_in = int(str(tok_resp.get("expires_in", 5184000)))
    if not access_token:
        raise RuntimeError("Resposta do LinkedIn não trouxe access_token.")

    _, _, userinfo = http_json(
        "https://api.linkedin.com/v2/userinfo",
        headers={"Authorization": f"Bearer {access_token}"},
    )
    sub = str(userinfo.get("sub", "")).strip()
    if not sub:
        raise RuntimeError("Não foi possível obter 'sub' em /v2/userinfo.")

    person_urn = f"urn:li:person:{sub}"
    expires_at = (datetime.now(timezone.utc) + timedelta(seconds=expires_in)).strftime("%Y-%m-%d")
    save_env(
        {
            "LINKEDIN_ACCESS_TOKEN": access_token,
            "LINKEDIN_PERSON_URN": person_urn,
            "LINKEDIN_TOKEN_EXPIRES_AT": expires_at,
        }
    )
    print(f"Autenticado com sucesso! URN={person_urn} · Token salvo em {ENV_PATH} (expira em {expires_at}).")
    return 0


def upload_media(
    file_path: Path,
    person_urn: str,
    token: str,
    api_version: str,
) -> tuple[str, str]:
    """Faz upload de imagem ou PDF para o LinkedIn e devolve `(kind, urn)`."""
    ext = file_path.suffix.lower()
    if ext in IMAGE_EXTS:
        init_url = "https://api.linkedin.com/rest/images?action=initializeUpload"
        kind = "image"
    elif ext in PDF_EXTS:
        init_url = "https://api.linkedin.com/rest/documents?action=initializeUpload"
        kind = "document"
    else:
        raise ValueError(f"Formato não suportado ({file_path.name}). Use PNG, JPG, GIF ou PDF.")

    _, _, init_resp = http_json(
        init_url,
        method="POST",
        headers=rest_headers(token, api_version),
        payload={"initializeUploadRequest": {"owner": person_urn}},
    )
    value = init_resp.get("value")
    if not isinstance(value, dict):
        raise RuntimeError(f"Resposta inesperada ao inicializar upload de {file_path.name}: {init_resp}")

    upload_url = str(value["uploadUrl"])
    asset_urn = str(value[kind])
    http_upload_binary(upload_url, file_path, token)
    return kind, asset_urn


def build_post_payload(
    person_urn: str,
    caption: str,
    uploaded: list[tuple[str, str, str]],
) -> dict[str, object]:
    """Monta o JSON oficial de `POST /rest/posts`."""
    payload: dict[str, object] = {
        "author": person_urn,
        "commentary": caption,
        "visibility": "PUBLIC",
        "distribution": {
            "feedDistribution": "MAIN_FEED",
            "targetEntities": [],
            "thirdPartyDistributionChannels": [],
        },
        "lifecycleState": "PUBLISHED",
        "isReshareDisabledByAuthor": False,
    }
    if not uploaded:
        return payload

    kinds = {k for k, _, _ in uploaded}
    if kinds == {"document"}:
        if len(uploaded) > 1:
            raise ValueError("Envie apenas 1 arquivo PDF por post (carrossel).")
        _, urn, name = uploaded[0]
        payload["content"] = {"media": {"id": urn, "title": Path(name).stem}}
        return payload

    if kinds != {"image"}:
        raise ValueError("Não misture PDF e imagens no mesmo post via API.")

    if len(uploaded) == 1:
        _, urn, name = uploaded[0]
        payload["content"] = {"media": {"id": urn, "altText": Path(name).stem}}
    else:
        payload["content"] = {
            "multiImage": {
                "images": [{"id": urn, "altText": Path(name).stem} for _, urn, name in uploaded]
            }
        }
    return payload


def cmd_post(args: argparse.Namespace) -> int:
    """Publica post e tenta enviar o 1º comentário."""
    md_path = Path(args.file)
    if not md_path.exists():
        print(f"Arquivo não encontrado: {md_path}", file=sys.stderr)
        return 1

    caption, comment = extract_post_sections(md_path)
    placeholders = find_placeholders(caption) + ([] if args.no_comment else find_placeholders(comment))
    if placeholders and not args.allow_placeholders:
        print(f"Abortado: preencha os placeholders antes de publicar: {placeholders}", file=sys.stderr)
        return 1

    media_paths = [Path(p) for p in (args.images or [])]
    for mp in media_paths:
        if not mp.exists():
            print(f"Mídia não encontrada: {mp}", file=sys.stderr)
            return 1

    if args.dry_run:
        print("=== DRY RUN (nada enviado) ===")
        print(f"Arquivo: {md_path}")
        print(f"Legenda: {len(caption)} chars")
        print(f"Comentário: {len(comment)} chars ({'ignorado' if args.no_comment else 'será enviado'})")
        print(f"Mídias ({len(media_paths)}): {[m.name for m in media_paths]}")
        return 0

    env = load_env()
    token = env.get("LINKEDIN_ACCESS_TOKEN", "").strip()
    person_urn = env.get("LINKEDIN_PERSON_URN", "").strip()
    if not token or not person_urn:
        print("Token/URN ausentes. Rode primeiro: python scripts/linkedin_post.py auth", file=sys.stderr)
        return 1

    uploaded: list[tuple[str, str, str]] = []
    for mp in media_paths:
        kind, urn = upload_media(mp, person_urn, token, args.version)
        uploaded.append((kind, urn, mp.name))
        print(f"Upload concluído: {mp.name} -> {urn}")

    payload = build_post_payload(person_urn, caption, uploaded)
    status, resp_headers, _ = http_json(
        "https://api.linkedin.com/rest/posts",
        method="POST",
        headers=rest_headers(token, args.version),
        payload=payload,
    )
    post_urn = resp_headers.get("x-restli-id", "")
    post_url = f"https://www.linkedin.com/feed/update/{post_urn}/" if post_urn else "(URN não retornado)"
    print(f"Post publicado (HTTP {status}): {post_url}")

    if comment and not args.no_comment and post_urn:
        encoded_urn = urllib.parse.quote(post_urn, safe="")
        try:
            c_status, _, _ = http_json(
                f"https://api.linkedin.com/rest/socialActions/{encoded_urn}/comments",
                method="POST",
                headers=rest_headers(token, args.version),
                payload={
                    "actor": person_urn,
                    "object": post_urn,
                    "message": {"text": comment, "attributes": []},
                },
            )
            print(f"1º comentário publicado (HTTP {c_status}).")
        except RuntimeError as exc:
            print(
                f"Aviso: post foi publicado, mas o 1º comentário retornou erro ({exc}).\n"
                f"Cole manualmente em {post_url}:\n\n{comment}",
                file=sys.stderr,
            )
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Publicador oficial do LinkedIn via Posts API")
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("auth", help="Autorizar via navegador e salvar token em ~/.linkedin_publisher.env")

    p_post = sub.add_parser("post", help="Publicar post a partir de um .md em posts/")
    p_post.add_argument("--file", required=True, help="Caminho do arquivo .md (seções ## 2. e ## 3.)")
    p_post.add_argument("--images", nargs="*", default=[], help="Imagens (PNG/JPG/GIF) ou 1 PDF")
    p_post.add_argument("--version", default=DEFAULT_API_VERSION, help="Header Linkedin-Version (YYYYMM)")
    p_post.add_argument("--no-comment", action="store_true", help="Não enviar o 1º comentário")
    p_post.add_argument("--allow-placeholders", action="store_true", help="Permitir [placeholders]")
    p_post.add_argument("--dry-run", action="store_true", help="Validar arquivo e mídias sem publicar")
    return parser


def main() -> int:
    args = build_parser().parse_args()
    if args.command == "auth":
        return cmd_auth()
    return cmd_post(args)


if __name__ == "__main__":
    raise SystemExit(main())
