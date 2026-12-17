#!/usr/bin/env python3
"""Incremental Telegram (Kodu) fetcher and 1-click forensic report generator via agy."""

from __future__ import annotations

import argparse
import asyncio
import json
import os
import re
import shutil
import subprocess
import sys
from datetime import datetime
from pathlib import Path
from typing import Any

from telethon import TelegramClient
from telethon.tl.types import MessageEntityTextUrl, MessageEntityUrl

BASE_DIR = Path(__file__).resolve().parent
CONFIG_FILE = BASE_DIR / "config.json"
STATE_FILE = BASE_DIR / "estado.json"
RUNS_DIR = BASE_DIR / "runs"
REPORTS_DIR = BASE_DIR / "relatorios"
SESSION_PATH = BASE_DIR / "kodu_radar.session"
TRUST_BIN = Path.home() / ".local" / "bin" / "agy-trust-dir"
URL_REGEX = re.compile(r"https?://[^\s\)\]>\"'`]+")


def load_json(path: Path, default: dict[str, Any] | None = None) -> dict[str, Any]:
    """Load a JSON file or return a copy of default when missing/invalid."""
    if not path.exists():
        return dict(default or {})
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return dict(default or {})


def save_json(path: Path, data: dict[str, Any]) -> None:
    """Atomically write JSON data with UTF-8 encoding."""
    tmp_path = path.with_suffix(".json.tmp")
    tmp_path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    tmp_path.replace(path)


def load_env_file(path: Path) -> dict[str, str]:
    """Parse key=value pairs from a .env file without mutating process env."""
    env: dict[str, str] = {}
    if not path.exists():
        return env
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        env[key.strip()] = value.strip().strip('"').strip("'")
    return env


def notify(title: str, body: str, urgency: str = "normal") -> None:
    """Send a KDE/desktop notification on a best-effort basis."""
    if not shutil.which("notify-send"):
        return
    try:
        subprocess.run(
            ["notify-send", "--app-name=Kodu Radar", f"--urgency={urgency}", title, body],
            check=False,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
    except OSError:
        pass


def ensure_session_file(source: Path, target: Path) -> None:
    """Seed local Telethon session from existing export session on first run."""
    if target.exists():
        return
    if not source.exists():
        raise FileNotFoundError(f"Sessão Telegram não encontrada em: {source}")
    shutil.copy2(source, target)


def extract_entity_urls(msg: Any) -> list[str]:
    """Extract URLs from Telethon text entities (including hidden hyperlinks)."""
    urls: list[str] = []
    raw_text = msg.raw_text or ""
    for ent in msg.entities or []:
        if isinstance(ent, MessageEntityTextUrl) and ent.url:
            urls.append(ent.url)
        elif isinstance(ent, MessageEntityUrl):
            snippet = raw_text[ent.offset : ent.offset + ent.length]
            if snippet:
                urls.append(snippet)
    return urls


def format_message_text(msg: Any) -> str:
    """Build single-line message text preserving Markdown links and entity URLs."""
    text = (msg.text or msg.raw_text or "").strip()
    for url in extract_entity_urls(msg):
        if url not in text:
            text = f"{text} ({url})".strip()
    return text.replace("\n", " ").replace("\r", "")


def format_sender_object(sender: Any) -> str:
    """Format a Telethon User/Channel/Chat object into a readable display name."""
    if sender is None:
        return "Desconhecido"
    first = getattr(sender, "first_name", None)
    last = getattr(sender, "last_name", None)
    if first or last:
        return f"{first or ''} {last or ''}".strip()
    return getattr(sender, "title", None) or getattr(sender, "username", None) or "Desconhecido"


async def resolve_sender_name(msg: Any, cache: dict[int, str]) -> str:
    """Resolve message sender name using an in-memory cache."""
    sender_id = getattr(msg, "sender_id", None)
    if sender_id is not None and sender_id in cache:
        return cache[sender_id]
    sender = msg.sender
    if sender is None:
        try:
            sender = await msg.get_sender()
        except Exception:
            sender = None
    name = format_sender_object(sender)
    if sender_id is not None:
        cache[sender_id] = name
    return name


async def resolve_group_entity(client: TelegramClient, group_id: int, group_name: str) -> Any:
    """Resolve target Telegram group entity by ID, falling back to dialog search."""
    try:
        return await client.get_entity(group_id)
    except Exception:
        target_lower = group_name.strip().lower()
        async for dialog in client.iter_dialogs():
            ent_id = getattr(dialog.entity, "id", None)
            if dialog.id == group_id or ent_id == abs(group_id) or (dialog.name or "").strip().lower() == target_lower:
                return dialog.entity
    raise RuntimeError(f"Grupo '{group_name}' (ID {group_id}) não encontrado nos diálogos.")


def resolve_path(raw_path: str | Path) -> Path:
    """Resolve user-home (~) and relative paths against BASE_DIR."""
    expanded = Path(os.path.expanduser(str(raw_path)))
    return expanded if expanded.is_absolute() else (BASE_DIR / expanded).resolve()


async def fetch_incremental_messages(
    cfg: dict[str, Any], min_id: int, limit: int | None = None
) -> dict[str, Any]:
    """Fetch new messages from Telegram strictly after min_id in chronological order."""
    env_candidates = [BASE_DIR / ".env"]
    if cfg.get("telegram_env_file"):
        env_candidates.insert(0, resolve_path(cfg["telegram_env_file"]))
    env: dict[str, str] = {}
    for candidate in env_candidates:
        env.update(load_env_file(candidate))
    api_id = int(env.get("TELEGRAM_API_ID") or os.environ["TELEGRAM_API_ID"])
    api_hash = env.get("TELEGRAM_API_HASH") or os.environ["TELEGRAM_API_HASH"]

    session_source = resolve_path(cfg.get("telegram_session_source") or SESSION_PATH)
    ensure_session_file(session_source, SESSION_PATH)
    min_len = int(cfg.get("min_text_length", 4))
    client = TelegramClient(str(SESSION_PATH.with_suffix("")), api_id, api_hash)

    await client.connect()
    try:
        if not await client.is_user_authorized():
            raise RuntimeError(
                f"Sessão Telethon em {SESSION_PATH} não está autorizada. "
                "Reautentique sua sessão Telethon antes de continuar."
            )

        entity = await resolve_group_entity(client, int(cfg["group_id"]), cfg["group_name"])
        sender_cache: dict[int, str] = {}
        saved: list[dict[str, Any]] = []
        total_scanned = 0
        max_seen_id = min_id
        max_seen_date: str | None = None

        async for msg in client.iter_messages(entity, min_id=min_id, reverse=True, limit=limit):
            total_scanned += 1
            local_dt = msg.date.astimezone()
            if msg.id > max_seen_id:
                max_seen_id = msg.id
                max_seen_date = local_dt.isoformat(timespec="seconds")

            if getattr(msg, "action", None) is not None:
                continue

            entity_urls = extract_entity_urls(msg)
            clean_text = format_message_text(msg)
            if len(clean_text) < min_len and not entity_urls:
                continue

            sender_name = await resolve_sender_name(msg, sender_cache)
            entry: dict[str, Any] = {
                "id": msg.id,
                "date": local_dt.isoformat(timespec="seconds"),
                "day": local_dt.strftime("%Y-%m-%d"),
                "time": local_dt.strftime("%H:%M:%S"),
                "from": sender_name,
                "text": clean_text,
            }
            if msg.reply_to_msg_id:
                entry["reply_to_message_id"] = msg.reply_to_msg_id
            saved.append(entry)

        return {
            "total_scanned": total_scanned,
            "max_seen_id": max_seen_id,
            "max_seen_date": max_seen_date,
            "messages": saved,
        }
    finally:
        await client.disconnect()


def write_historico_md(messages: list[dict[str, Any]], output_path: Path) -> None:
    """Render cleaned messages grouped by day headers matching clean_telegram.py."""
    lines: list[str] = []
    current_day = ""
    for msg in messages:
        if msg["day"] != current_day:
            lines.append(f"\n### {msg['day']}\n")
            current_day = msg["day"]
        lines.append(f"**{msg['from']}** ({msg['time']}): {msg['text']}\n")
    output_path.write_text("".join(lines), encoding="utf-8")


def extract_unique_urls(text: str) -> list[str]:
    """Return sorted unique HTTP(S) URLs present in text."""
    return sorted(set(URL_REGEX.findall(text)))


def trust_workspace(path: Path) -> None:
    """Register directory in agy trustedWorkspaces when helper is available."""
    if TRUST_BIN.exists():
        subprocess.run([str(TRUST_BIN), str(path)], check=False, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def run_agy_audit(run_dir: Path, prompt_file: Path, cfg: dict[str, Any]) -> tuple[int, Path]:
    """Execute agy in print mode to audit historico.md and write novidades_e_metodos.md."""
    if not shutil.which("agy"):
        raise RuntimeError("Comando 'agy' não encontrado no PATH.")
    if not prompt_file.exists():
        raise FileNotFoundError(f"Prompt não encontrado em: {prompt_file}")

    trust_workspace(BASE_DIR)
    trust_workspace(run_dir)

    historico_path = run_dir / "historico.md"
    report_path = run_dir / "novidades_e_metodos.md"
    log_path = run_dir / "agy_run.log"

    instruction = (
        f"Leia integralmente o prompt forense em {prompt_file} e execute-o passo a passo sobre o arquivo "
        f"{historico_path} (lendo 100% das linhas em blocos sequenciais de 500 a 800 linhas, sem pular trechos). "
        f"Salve o relatório final exatamente em {report_path}. "
        f"Antes de encerrar, execute uma checagem em Python comparando todas as URLs de {historico_path} com "
        f"{report_path} para garantir 100% de cobertura na Auditoria de Cobertura e nenhuma alucinação."
    )

    cmd = [
        "agy",
        "--dangerously-skip-permissions",
        "--disable-slash-commands",
        "--add-dir",
        str(prompt_file.parent),
        "--print-timeout",
        str(cfg.get("agy_timeout", "0s")),
    ]
    if cfg.get("agy_model"):
        cmd.extend(["--model", str(cfg["agy_model"])])
    if cfg.get("agy_effort"):
        cmd.extend(["--effort", str(cfg["agy_effort"])])
    cmd.append(f"--print={instruction}")

    with log_path.open("w", encoding="utf-8") as log_file:
        proc = subprocess.Popen(
            cmd,
            cwd=str(run_dir),
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            bufsize=1,
        )
        assert proc.stdout is not None
        for line in proc.stdout:
            sys.stdout.write(line)
            sys.stdout.flush()
            log_file.write(line)
        return_code = proc.wait()

    return return_code, report_path


def update_symlink(link_path: Path, target: Path) -> None:
    """Replace symlink atomically."""
    tmp_link = link_path.with_name(f".{link_path.name}.tmp")
    if tmp_link.exists() or tmp_link.is_symlink():
        tmp_link.unlink()
    tmp_link.symlink_to(target)
    tmp_link.replace(link_path)


def open_report(report_path: Path) -> None:
    """Open generated markdown report in desktop default viewer without blocking."""
    opener = shutil.which("xdg-open")
    if not opener:
        return
    subprocess.Popen(
        [opener, str(report_path)],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        start_new_session=True,
    )


def push_report_to_git(archived_report: Path, run_stamp: str) -> None:
    """Best-effort git add/commit/push for the archived markdown report."""
    if not (BASE_DIR / ".git").exists() or not shutil.which("git"):
        return
    rel_path = archived_report.relative_to(BASE_DIR)
    try:
        subprocess.run(["git", "-C", str(BASE_DIR), "add", "--", str(rel_path)], check=True)
        diff = subprocess.run(
            ["git", "-C", str(BASE_DIR), "diff", "--cached", "--quiet", "--", str(rel_path)],
            check=False,
        )
        if diff.returncode == 0:
            return
        subprocess.run(
            ["git", "-C", str(BASE_DIR), "commit", "-m", f"docs(relatorios): adiciona varredura {run_stamp}"],
            check=True,
        )
        subprocess.run(["git", "-C", str(BASE_DIR), "push"], check=True)
        print(f"☁️  Relatório enviado ao GitHub: {rel_path}")
    except subprocess.CalledProcessError as exc:
        print(f"⚠️  Não foi possível enviar {rel_path} ao GitHub agora: {exc}", file=sys.stderr)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Varredura incremental do grupo Kodu (Telegram) + relatório via agy.")
    parser.add_argument("--since-id", type=int, help="Sobrescrever o ID da última mensagem lida.")
    parser.add_argument("--limit", type=int, help="Limitar quantidade de mensagens buscadas (útil para testes).")
    parser.add_argument("--no-ai", action="store_true", help="Apenas baixar e gerar historico.md sem rodar o agy.")
    parser.add_argument("--dry-run", action="store_true", help="Mostrar quantas mensagens novas existem sem gravar estado.")
    parser.add_argument("--model", type=str, help="Sobrescrever modelo do agy.")
    parser.add_argument("--effort", type=str, help="Sobrescrever esforço do agy (low|medium|high|xhigh|max).")
    parser.add_argument("--git-push", action="store_true", help="Fazer commit e push do relatório arquivado em relatorios/.")
    parser.add_argument("--publish-site", action="store_true", help="Exportar HTML e publicar no site (hugopedro.tech/radar/).")
    parser.add_argument("--no-publish-site", action="store_true", help="Não publicar no site nesta execução.")
    parser.add_argument("--no-open", action="store_true", help="Não abrir o relatório automaticamente ao final.")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    if not CONFIG_FILE.exists():
        print(
            f"❌ Configuração não encontrada: {CONFIG_FILE}\n"
            f"Copie {BASE_DIR / 'config.example.json'} para {CONFIG_FILE} e preencha seus dados.",
            file=sys.stderr,
        )
        return 1
    cfg = load_json(CONFIG_FILE)
    state = load_json(STATE_FILE, {"last_message_id": 0, "runs": []})

    if args.model:
        cfg["agy_model"] = args.model
    if args.effort:
        cfg["agy_effort"] = args.effort

    min_id = args.since_id if args.since_id is not None else int(state.get("last_message_id", 0))
    last_date = state.get("last_message_date", "início")

    print("=" * 68)
    print(f"🔎 Kodu Radar — Varredura Incremental ({cfg.get('group_name', 'Kodu')})")
    print(f"📌 Último checkpoint: ID {min_id} ({last_date})")
    print("=" * 68)

    result = asyncio.run(fetch_incremental_messages(cfg, min_id=min_id, limit=args.limit))
    messages = result["messages"]
    total_scanned = result["total_scanned"]
    max_seen_id = int(result["max_seen_id"])
    max_seen_date = result["max_seen_date"]

    print(f"📥 Mensagens novas lidas no Telegram: {total_scanned} | Úteis após filtro: {len(messages)}")

    if args.dry_run:
        if messages:
            print(f"🕒 Intervalo encontrado: {messages[0]['date']} -> {messages[-1]['date']} (IDs {messages[0]['id']}..{messages[-1]['id']})")
        print("🧪 Dry-run concluído; nenhum arquivo ou estado foi alterado.")
        return 0

    if not messages:
        if max_seen_id > min_id and not args.limit:
            state["last_message_id"] = max_seen_id
            state["last_message_date"] = max_seen_date or state.get("last_message_date")
            state["last_run_at"] = datetime.now().astimezone().isoformat(timespec="seconds")
            save_json(STATE_FILE, state)
        msg_info = f"Nenhuma mensagem técnica nova desde {last_date} (ID {min_id})."
        print(f"✅ {msg_info}")
        notify("Kodu Radar", msg_info)
        return 0

    run_stamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    run_dir = RUNS_DIR / run_stamp
    run_dir.mkdir(parents=True, exist_ok=True)

    raw_path = run_dir / "raw_messages.json"
    historico_path = run_dir / "historico.md"
    save_json(
        raw_path,
        {
            "group_name": cfg.get("group_name"),
            "group_id": cfg.get("group_id"),
            "from_message_id": messages[0]["id"],
            "to_message_id": max_seen_id,
            "from_date": messages[0]["date"],
            "to_date": max_seen_date or messages[-1]["date"],
            "messages": messages,
        },
    )
    write_historico_md(messages, historico_path)

    historico_text = historico_path.read_text(encoding="utf-8")
    urls_in_historico = extract_unique_urls(historico_text)
    print(f"📝 historico.md salvo em: {historico_path}")
    print(f"📊 Período: {messages[0]['date']} -> {messages[-1]['date']} | URLs únicas: {len(urls_in_historico)}")

    if args.no_ai:
        print("⏭️  Flag --no-ai ativa: etapa do agy ignorada e estado preservado.")
        return 0

    print("\n🤖 Executando auditoria forense via Antigravity CLI (agy)...")
    notify("Kodu Radar", f"Baixadas {len(messages)} mensagens. Gerando relatório via agy...")
    prompt_file = resolve_path(cfg.get("prompt_file") or (BASE_DIR / "prompt_para_fazer_a_limpa_turco.md"))
    rc, report_path = run_agy_audit(run_dir, prompt_file, cfg)

    if rc != 0 or not report_path.exists() or report_path.stat().st_size < 200:
        err_msg = f"Falha ao gerar relatório (exit={rc}). Checkpoint preservado em ID {min_id}."
        print(f"\n❌ {err_msg}", file=sys.stderr)
        notify("Kodu Radar — Erro", err_msg, urgency="critical")
        return 1

    report_text = report_path.read_text(encoding="utf-8")
    missing_urls = [u for u in urls_in_historico if u not in report_text]

    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    archived_report_path = REPORTS_DIR / f"{run_stamp}_novidades_e_metodos.md"
    shutil.copy2(report_path, archived_report_path)

    now_iso = datetime.now().astimezone().isoformat(timespec="seconds")
    state["last_message_id"] = max_seen_id
    state["last_message_date"] = max_seen_date or messages[-1]["date"]
    state["last_run_at"] = now_iso
    state["last_run_dir"] = str(run_dir)
    state["last_report_path"] = str(report_path)
    state.setdefault("runs", []).append(
        {
            "run_at": now_iso,
            "from_message_id": messages[0]["id"],
            "to_message_id": max_seen_id,
            "from_date": messages[0]["date"],
            "to_date": max_seen_date or messages[-1]["date"],
            "messages_saved": len(messages),
            "urls_count": len(urls_in_historico),
            "missing_urls_count": len(missing_urls),
            "run_dir": str(run_dir),
            "report_path": str(report_path),
            "archived_report_path": str(archived_report_path),
        }
    )
    save_json(STATE_FILE, state)

    update_symlink(BASE_DIR / "ULTIMO_RELATORIO.md", report_path)
    update_symlink(BASE_DIR / "ultimo_historico.md", historico_path)
    update_symlink(BASE_DIR / "ultima_execucao", run_dir)

    print("\n" + "=" * 68)
    print(f"✅ Relatório gerado: {report_path}")
    print(f"📁 Arquivado em: {archived_report_path}")
    print(f"🔗 Atalho atualizado: {BASE_DIR / 'ULTIMO_RELATORIO.md'}")
    print(f"🔍 Auditoria URLs: {len(urls_in_historico) - len(missing_urls)}/{len(urls_in_historico)} presentes no relatório.")
    if missing_urls:
        print("⚠️  URLs ausentes detectadas na checagem final:")
        for u in missing_urls:
            print(f"   - {u}")
    print("=" * 68)

    if args.git_push or cfg.get("auto_git_push", False):
        push_report_to_git(archived_report_path, run_stamp)

    open_target = report_path
    should_publish_site = (args.publish_site or cfg.get("auto_publish_site", False)) and not args.no_publish_site
    if should_publish_site and cfg.get("site_repo_dir"):
        try:
            import publish_site

            site_dir = resolve_path(cfg["site_repo_dir"])
            subpath = str(cfg.get("site_subpath", "radar"))
            base_url = str(cfg.get("site_base_url", "https://hugopedro.tech/radar/"))
            pub = publish_site.publish_all(
                REPORTS_DIR,
                site_dir,
                subpath=subpath,
                base_url=base_url,
                do_push=True,
                label=run_stamp,
            )
            print(f"🌐 Relatório HTML publicado ({pub['count']} no painel): {pub['live_url']}")
            if pub.get("latest_html") and Path(pub["latest_html"]).exists():
                open_target = Path(pub["latest_html"])
        except Exception as exc:
            print(f"⚠️  Erro ao publicar relatório HTML no site: {exc}", file=sys.stderr)

    notify("Kodu Radar Concluído", f"{len(messages)} msgs processadas. Relatório pronto!")
    if not args.no_open:
        open_report(open_target)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
