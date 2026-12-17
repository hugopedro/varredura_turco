# varredura_turco

Automação incremental em **1 clique** para coletar mensagens novas de um grupo do Telegram (em turco), limpar ruídos preservando 100% dos sinais técnicos e gerar um relatório forense em **PT-BR** (`novidades_e_metodos.md`) via **Antigravity CLI (`agy`)**.

## ✨ O que ele faz

1. **Coleta incremental via Telethon:** lê apenas as mensagens com `id > last_message_id` desde a última execução concluída (sem repetir nem pular mensagens).
2. **Preservação de sinais técnicos:** mantém URLs explícitas e links embutidos em entidades (`MessageEntityTextUrl`), agrupando por data local (`### YYYY-MM-DD`) em `historico.md`.
3. **Auditoria forense automatizada (`agy --print`):** aplica o prompt em `prompt_para_fazer_a_limpa_turco.md` para traduzir (Turco → PT-BR), consolidar threads, evitar falsos cognatos (ex.: `bin tl` = 1.000 TL, não BIN de cartão) e gerar `novidades_e_metodos.md`.
4. **Checkpoint seguro:** só avança o `estado.json` depois que o relatório é gerado e auditado quanto à cobertura de URLs.
5. **Atalho 1-clique:** acompanha o progresso no Ghostty, envia notificação desktop (`notify-send`), atualiza o symlink `ULTIMO_RELATORIO.md` e abre o arquivo no visualizador padrão (`xdg-open`).

## 📁 Estrutura do Projeto

- `kodu_radar.py`: coletor incremental Telethon + orquestrador do `agy` + checagem de URLs.
- `publish_site.py`: exporta todos os relatórios `.md` para páginas HTML estáticas com painel lateral esquerdo e publica automaticamente no repositório do site (`hugopedro.tech/radar/`).
- `rodar_kodu_radar.sh`: wrapper bash com trava de concorrência (`lockdir`) e modo `--gui` (Ghostty).
- `prompt_para_fazer_a_limpa_turco.md`: prompt forense com regras anti-alucinação, glossário Turco → PT-BR e estrutura do relatório.
- `relatorios/`: histórico versionado dos relatórios `.md` gerados (`YYYY-MM-DD_HH-MM-SS_novidades_e_metodos.md`).
- `config.example.json`: modelo de configuração do grupo, prompt, `auto_git_push` e `auto_publish_site`.
- `estado.example.json`: modelo de checkpoint inicial.
- `.env.example`: modelo para `TELEGRAM_API_ID` e `TELEGRAM_API_HASH`.

## ⚙️ Configuração

1. Instale as dependências:
   ```bash
   pip install telethon
   ```
   *(Certifique-se também de que o `agy` CLI esteja instalado e autenticado no `PATH`.)*

2. Crie sua configuração local a partir dos exemplos:
   ```bash
   cp .env.example .env
   cp config.example.json config.json
   cp estado.example.json estado.json
   ```

3. Preencha `.env` com `TELEGRAM_API_ID` e `TELEGRAM_API_HASH` (obtidos em `my.telegram.org`) e ajuste `config.json` com o `group_id` / `group_name` do grupo alvo.

4. Caso ainda não possua um arquivo `.session` do Telethon autenticado, gere-o previamente com o mesmo `TELEGRAM_API_ID`/`TELEGRAM_API_HASH` (ex.: `kodu_radar.session`).

## 🚀 Como Usar

- **Execução completa (terminal):**
  ```bash
  ./rodar_kodu_radar.sh
  ```
- **Modo 1-clique (Ghostty + abertura automática do relatório):**
  ```bash
  ./rodar_kodu_radar.sh --gui
  ```
- **Apenas checar quantas mensagens novas existem (`--dry-run`):**
  ```bash
  ./rodar_kodu_radar.sh --dry-run
  ```
- **Opções úteis:** `--no-ai`, `--since-id <ID>`, `--limit <N>`, `--model <MODELO>`, `--effort <NÍVEL>`, `--git-push`, `--no-open`.

## 🔒 Segurança

O `.gitignore` bloqueia `.env`, `*.session*`, `config.json`, `estado.json`, `runs/` e relatórios gerados para evitar vazamento acidental de credenciais, sessões do Telegram ou logs privados.
