#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
PYTHON_SCRIPT="$SCRIPT_DIR/kodu_radar.py"

if [[ "${1:-}" == "--gui" ]]; then
    shift
    if ! command -v ghostty >/dev/null 2>&1; then
        notify-send --app-name="Kodu Radar" --urgency=critical "Kodu Radar" "Ghostty não encontrado." 2>/dev/null || true
        exit 127
    fi
    exec ghostty \
        --gtk-single-instance=false \
        --title="Kodu Radar — Varredura Telegram" \
        --working-directory="$SCRIPT_DIR" \
        -e /usr/bin/bash -lc '"$1" --pause "${@:2}"' _ "$SCRIPT_DIR/rodar_kodu_radar.sh" "$@"
fi

pause_on_exit=false
args=()
for arg in "$@"; do
    if [[ "$arg" == "--pause" ]]; then
        pause_on_exit=true
    else
        args+=("$arg")
    fi
done

runtime_dir="${XDG_RUNTIME_DIR:-/tmp}"
lock_dir="$runtime_dir/hugo-kodu-radar.lockdir"
if ! mkdir -- "$lock_dir" 2>/dev/null; then
    notify-send --app-name="Kodu Radar" "Kodu Radar" "Já existe uma varredura em andamento." 2>/dev/null || true
    echo "⚠️  Já existe uma execução do Kodu Radar em andamento ($lock_dir)."
    if [[ "$pause_on_exit" == true ]]; then
        read -rp "Pressione Enter para fechar..." _
    fi
    exit 0
fi
cleanup() {
    rmdir -- "$lock_dir" 2>/dev/null || true
}
trap cleanup EXIT

set +e
python3 "$PYTHON_SCRIPT" "${args[@]}"
exit_code=$?
set -e

cleanup

if [[ "$pause_on_exit" == true ]]; then
    echo
    if [[ $exit_code -eq 0 ]]; then
        read -rp "✅ Concluído! Pressione Enter para fechar esta janela..." _
    else
        read -rp "❌ Ocorreu um erro (código $exit_code). Pressione Enter para fechar..." _
    fi
fi

exit "$exit_code"
