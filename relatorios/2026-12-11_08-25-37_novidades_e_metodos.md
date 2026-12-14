# ⚡ Panorama de Novidades, Métodos & IA

> **Arquivo Analisado:** `historico.md` | **Cobertura:** `2026-12-10 00:34:10` a `2026-12-11 08:13:15` | **Linhas/Msgs:** 647 linhas | **Idioma Original:** Turco (`tr`) → PT-BR

### 📋 Resumo Executivo & Destaques
* **Queda em massa de métodos Google AI Ultra/Pro & Bloqueios no Antigravity:** Diversos membros relataram revogação/cancelamento de assinaturas *Google AI Ultra* (com reembolso de US$ 3 em alguns casos), downgrade silencioso de contas *AI Pro* para comportamento de *Student/Trial* (exibindo apenas `Hydrogen` em vez de `Neon`) e desativação de contas no Antigravity por detecção de proxy/ferramentas terceiras (`Omniroute`, `OpenCodex`, `Pigea`). Em contrapartida, o `Liftgate` foi relatado sem banimentos até o momento, e surgiram workarounds de verificação via QR/Selfie em aba anônima móvel e método via `MuMu Emulator`.
* **Onda de APIs e Trials Gratuitos (GLM, DeepSeek 4.1 Flash, SubQ, Capacities, Discovery Intern-AI):** Foram compartilhados múltiplos endpoints gratuitos compatíveis com OpenAI/OpenCode: `discovery-api.intern-ai.org.cn/v1` (50M tokens/semana para GLM e DeepSeek), `api.runcomputer.id/v1` e `api.sandbase.ai/v1` (DeepSeek 4.1 Flash), `SubQ.ai` (4 dias sem limite, modelo `subq-savant 1.4` com suposta janela de 4M), `GLM ZCode` (7 dias de trial renovado diariamente) e `Capacities` (14 dias Pro sem cartão).
* **Novas Ferramentas Open-Source & Routers Locais:** Destaque para o lançamento/divulgação do **ACKit (`AgentContextKit`)** (túnel MCP local para conectar o ChatGPT Web ao PC sem terceiros e reduzir consumo de tokens), **GrokWebAPI** (`grok.com-to-openai` em `localhost:45080/v1` com rotação de cookies), **Telegravity** (controle remoto do Antigravity via bot do Telegram), **Kimodo** (animações para jogos da `nv-tlabs`) e o hub **OpenChamber** como alternativa ao OpenCode.
* **Créditos de US$ 500 no Claude Duet & Queda de Qualidade em Modelos:** Membros receberam US$ 500 de crédito no **Claude Duet** (relato de consumo de US$ 1,71 apenas ao enviar *"selam"*), enquanto usuários criticaram a degradação recente do `Opus 5.5` / `Mythos` e o consumo anômalo de contexto/cota no ChatGPT e em enxames de agentes (*swarms*).
* **SheerID & Compras Internacionais sem Imposto:** Distribuição pontual de 3 chaves de verificação SheerID (`guvenlink.net`) e uso do `mailonay.net` para AI Pro (~180 TL), além de discussão sobre pagamento de pacotes Claude de US$ 100 sem imposto (sugestão de selecionar país Zimbábue ou alternativas regionais; Bolívia citada para Ultra 20x a ~5.500 TL exigindo meio de pagamento boliviano).

### 🗂️ Índice Rápido de Itens Extraídos
| # | Data/Hora | Item / Ferramenta / Método | Categoria | Status | Autor(es) |
|---|-----------|----------------------------|-----------|--------|-----------|
| 1 | 10/12 03:30 | Capacities Pro (14 dias sem cartão) | Trial / Modelos IA | 🟢 Ativo / Confirmado | мєѕυт, TRKriptoCanavar |
| 2 | 10/12 04:58 | `google-qr-sms-auto-helper` | Automação / GitHub | ❓ Não confirmado | Pastalikek |
| 3 | 10/12 05:35 | Google AI Ultra / Pro / Student (Métodos, Revogações & Workarounds) | Assinaturas / Bypass | 🟡 Instável / Parcial | W3bayzes, Luffy, PoyrazBaki, мєѕυт, Okan, Mamii, Tevfik, Lexi Apps, Zetsu, Arda, Kerem Erdoğdu, Bysmartien, Eärendil ✨️ |
| 4 | 10/12 09:08 | Chaves SheerID (`guvenlink.net`) & `mailonay.net` | Verificação / Trial | 🟡 Instável / Parcial | Altay, Kerem Erdoğdu, Ysn D., Mamii |
| 5 | 10/12 10:06 | TokenRouter, Kilo Gateway & Duck Proxy | Routers / APIs Gratuitas | 🟡 Instável / Parcial | Enes Bey, Kerelek Lele, Redi (digest) |
| 6 | 10/12 11:42 | GLM ZCode / GLM-5.4 Coding Plan (Trial 7 dias) | Trial / Coding Plan | 🟢 Ativo / Confirmado | Mamii, SantanoGana, Vortex |
| 7 | 10/12 13:34 | Telegravity (Controle remoto Antigravity via Telegram) | Ferramenta / GitHub | 🟢 Ativo / Confirmado | Kerem Erdoğdu |
| 8 | 10/12 14:49 | GrokWebAPI (`grok.com-to-openai`) | Proxy Local / API | 🟢 Ativo / Confirmado | SahanFX |
| 9 | 10/12 16:28 | OpenChamber, T3 Code, Goat, Jcode & Pi harness | Harnesses / IDEs / CLIs | 🟢 Ativo / Confirmado | Zetsu, yeb, Kerelek Lele, Eärendil ✨️, Ömer (via Redi) |
| 10 | 10/12 17:50 | Claude Duet (Crédito de US$ 500) | Crédito / Plataforma IA | 🟢 Ativo / Confirmado | ettfcs, Mustafa, Bex, Furkan Ç |
| 11 | 10/12 19:04 | RunComputer & Sandbase (DeepSeek 4.1 Flash Free API) | API Gratuita | 🟢 Ativo / Confirmado | KadimKrallik |
| 12 | 10/12 23:40 | SubQ.ai (`subq-savant 1.4`, 4 dias grátis, 4M context) | Plataforma IA / Trial | 🟢 Ativo / Confirmado | SFCTN |
| 13 | 11/12 03:41 | Discovery Intern-AI (API Gratuita 50M/sem GLM & DeepSeek) | API Gratuita | 🟡 Instável / Parcial | Ai CenteTr Admin, Mücahit, Hüseyin D. |
| 14 | 11/12 04:13 | Oracle Free Tier (Ampere 2 OCPU / 12 GB RAM) | Infraestrutura / Cloud | 🟢 Ativo / Confirmado | Halil bb, мєѕυт, Tavan Taban, Nuilas, Hüseyin D. |
| 15 | 11/12 04:14 | Kimodo (`nv-tlabs/kimodo`) & `VideoTurko` | GitHub / Animação & Vídeo | 🟢 (`Kimodo`) / ❓ (`VideoTurko`) | deha, Nuilas |
| 16 | 11/12 05:48 | ACKit (`AgentContextKit`) | Ferramenta / MCP / GitHub | 🟢 Ativo / Confirmado | -_- , 𑲭PoyrazBaki |
| 17 | 11/12 07:00 | Fórum `linux.do` (Método Plus 1 mês grátis) | Método / Fórum | ❓ Não confirmado | deha |
| 18 | 10/12 19:23 | Links do X (`_mohansolo`, `LuminaBench`) | Referências / Benchmarks | ❓ Não confirmado | Zetsu, Mamii |

---

## 🔴 Novidades Mais Importantes & Métodos Principais

### 1. [10/12–11/12] Google AI Ultra / Pro / Student — Status dos Métodos, Revogações e Workarounds
> **Autor(es):** W3bayzes (10/12 05:35, 19:15, 21:11, 23:44), Luffy (10/12 05:42), мєѕυт (10/12 05:49, 05:53), 𑲭PoyrazBaki (10/12 05:51, 06:10, 06:16, 06:38), Arda (10/12 06:26), Kerem Erdoğdu (10/12 09:27, 09:48, 12:27, 12:43), Bysmartien (10/12 09:36, 17:58), Okan (10/12 12:16, 12:44), Mamii (10/12 12:41, 16:43, 16:47, 16:54, 19:14, 19:40), Zetsu (10/12 15:14, 20:48), F (10/12 11:05), Hüseyin D. (10/12 16:35), Tevfik (10/12 17:50, 19:44), Lexi Apps (10/12 20:41, 21:01, 21:14; 11/12 05:42), hypnas (10/12 23:12), Eärendil ✨️ (11/12 03:21), mustafaa (11/12 07:06) | **Link/Repo:** `https://t.me/kodu_group/30649/335376` e `https://x.com/zhuxufng154415/status/2128866250097045975` | **Status:** 🟡 Instável / Parcial / Exige Workaround | **Endpoint/Plataforma:** Google One / Antigravity (`agy`)

* **Contexto & Funcionamento:**
  * **Google AI Ultra:** Relatos generalizados de revogação/cancelamento de contas obtidas por métodos gratuitos ("ultra patladı", "geri alıyorlar"). `Zetsu` (10/12 15:14, 20:48) e `W3bayzes` (10/12 23:44) confirmaram reembolso de US$ 3 após o cancelamento; `hypnas` (10/12 23:12) caiu no 3º dia e `Lexi Apps` (10/12 20:43; 11/12 05:42) relatou duração de ~1 semana (7 dias). Rumor não confirmado sobre conta zerada com IP da Holanda (`F`, 10/12 11:05), contestado por `Mamii` (10/12 10:23) como desinformação/revenda de método gratuito. `Eärendil ✨️` (11/12 03:21) testou e confirmou que o **Ultra 20x na Bolívia sai por ~5.500 TL**, porém exige método de pagamento com localização boliviana.
  * **Google AI Pro (MuMu Emulator):** `Mamii` (10/12 12:41, 16:43, 16:47) compartilhou o método via `https://t.me/kodu_group/30649/335376`, indicando também que via SheerID sai por ~180 TL por 4 anos e promoção aleatória por 359 TL (ou ~140 TL em dólar boliviano, `Mamii` 10/12 19:40). `ENES` (10/12 16:54) afirmou que o método dá erro ao tentar assinar; `Mamii` respondeu que varia por conta.
  * **Método Conta TR (X):** `Tevfik` (10/12 17:50, 19:44) informou ter conseguido diretamente com conta da Turquia via `https://x.com/zhuxufng154415/status/2128866250097045975`, mas ao tentar em conta nova barrou na verificação de número mesmo usando outro aparelho. `Ertuğrul` (10/12 18:06) e `™Reco` (10/12 18:33) disseram que já foi fechado/não funcionou. `tnnft` (10/12 18:07) relatou erro ao clicar em *subscription* mesmo aparecendo gratuito.
  * **Google Student:** `Luffy` (10/12 05:42) relatou falha de aprovação em 2–3 contas. `мєѕυт` (10/12 05:49, 05:53) e `𑲭PoyrazBaki` (10/12 05:51) alertaram que documentos repetidos são rejeitados e os dados do formulário precisam bater exatamente com a imagem enviada.
* **Passo a Passo / Instalação / Configuração:**
  <details>
  <summary>Método MuMu Emulator (Google AI Pro) e Workaround de Verificação QR/Selfie no Antigravity</summary>

  **A) Método MuMu Emulator (por Mamii — 10/12 16:47):**
  1. Instalar o **MuMu Emulator** no PC e criar uma instância **Android 12**.
  2. Instalar o **Google One** pela Play Store e fazer login na conta Google.
  3. Verificar tanto na Play Store quanto no Google One se a conta está logada corretamente.
  4. Executar o arquivo `开通Pro试用叠加.bat`.
  5. Se o `.bat` der erro ou a tela de pagamento não aparecer no player, fechar os aplicativos e executar o `.bat` novamente.

  **B) Antigravity QR / Verificação Facial (por Okan — 10/12 12:16):**
  1. No PC, abrir o **PowerShell**, digitar `agy` e fazer login na conta Google que pede verificação.
  2. Copiar a URL longa exibida abaixo do aviso `"Eligibility check failed"` (`https://accounts.google.com/v3/signin/continue?plt=...`).
     - **Não clicar no link no PC**, senão ele quebra.
     - Como o terminal quebra o link em várias linhas, usar ChatGPT/Gemini para remover as quebras de linha e juntar em uma única URL.
  3. Enviar a URL inteira para o celular e abrir em uma **Aba Anônima vazia** no navegador do celular.
  4. Ao logar na mesma conta Google, aparecerá a tela de verificação facial/selfie; concluir o processo.
  5. No PC, fechar e reabrir o `agy` — a conta estará liberada.
  - **Requisito:** PC e celular devem estar na **mesma rede** (ambos sem VPN ou na mesma localização).
  </details>
* **Observações, Workarounds & Contrapontos do Chat:**
  * Contas *Pro* sem pagamento estão sofrendo downgrade funcional no Antigravity para comportamento de *Student/Trial* (exibindo apenas `Hydrogen` e ocultando `Neon`, segundo `𑲭PoyrazBaki` 10/12 06:10–06:38 e `Kerem Erdoğdu` 10/12 09:27, 12:27).
  * Verificação de idade/selfie destravou para `Bysmartien` (10/12 09:36) e `mustafaa` (11/12 07:06–07:07), mas não resolveu para `Kerem Erdoğdu` (10/12 09:37, 09:48 — continuou só com `Hydrogen` mesmo após logout/login) nem para `Lexi Apps` (10/12 21:14).
  * `Zetsu` (10/12 15:16) confirmou que a cota do Antigravity em **contas Família é compartilhada** (não multiplica por membro).

---

### 2. [10/12] GrokWebAPI (`grok.com-to-openai`) — Proxy Local para API OpenAI Gratuita
> **Autor(es):** SahanFX (10/12 14:49:52) | **Link/Repo:** `https://github.com/anojndr/grok.com-to-openai` | **Status:** 🟢 Ativo / Confirmado | **Endpoint/Plataforma:** `http://localhost:45080/v1` / `http://127.0.0.1:45080`

* **Contexto & Funcionamento:** Ferramenta open-source que agrupa múltiplas contas web do Grok em um servidor proxy local, convertendo-as para o formato padrão OpenAI API com rotação automática de contas e gerenciamento de limites.
* **Passo a Passo / Instalação / Configuração:**
  <details>
  <summary>Configuração do GrokWebAPI</summary>

  1. Baixar o repositório `https://github.com/anojndr/grok.com-to-openai` e instalar as dependências.
  2. Copiar `.env.example` para `.env`.
  3. Adicionar os cookies das contas Grok (`sso` e `sso-rw`) no formato **Netscape** dentro do arquivo `accounts.txt`, uma linha por conta.
  4. Iniciar o servidor local (ativo em `http://127.0.0.1:45080`).
  5. Conectar o OpenCode ou qualquer cliente compatível com OpenAI ao endpoint `http://localhost:45080/v1`.
  </details>
* **Parâmetros, Modelos, Limites & Requisitos:** Suporta os modelos `grok-fast`, `grok-auto`, `grok-expert`, `grok-heavy` e `grok-build` sem custo de API.

---

### 3. [11/12] ACKit (`AgentContextKit`) — Túnel MCP Local para ChatGPT Web & Gestão de Contexto
> **Autor(es):** `-_-` (11/12 05:48:47, 07:52:00), `𑲭PoyrazBaki` (11/12 07:50:14, 08:00:56) | **Link/Repo:** `https://github.com/Cynrath/agent-context-kit` | **Status:** 🟢 Ativo / Confirmado | **Endpoint/Plataforma:** Local MCP / Desktop / CLI / SDK / VS Code / GitHub Actions

* **Contexto & Funcionamento:** Projeto open-source desenvolvido por `-_-` (licença MIT, *offline-first* e sem telemetria). Permite conectar o **ChatGPT Web** diretamente ao computador local via túnel MCP seguro (sem servidores de terceiros), permitindo que o ChatGPT leia/edite arquivos e execute comandos locais pela aba de plugins. Também integra com Codex, Claude Code, Gemini e outros agentes.
* **Parâmetros, Modelos, Limites & Requisitos:** Foca em otimização de contexto (evitando que o agente releia o projeto inteiro), redução de consumo de tokens/cota, rastreamento de tarefas/evidências de testes e análise de segurança/repositório. `𑲭PoyrazBaki` observou que parece atuar junto ao VS Code.

---

### 4. [10/12] Telegravity — Controle Remoto do Antigravity via Bot do Telegram
> **Autor(es):** Kerem Erdoğdu (10/12 12:10, 12:12, 12:20, 12:48, 13:34:51), Bysmartien (10/12 12:10, 12:12, 12:20) | **Link/Repo:** `https://github.com/keremerdogdu92/telegravity` | **Status:** 🟢 Ativo / Confirmado | **Endpoint/Plataforma:** Antigravity + Telegram Bot

* **Contexto & Funcionamento:** Repositório criado e atualizado por `Kerem Erdoğdu` para gerenciar e operar o Antigravity remotamente pelo celular via bot do Telegram (exige deixar o PC ligado executando o serviço). Permite inclusive alternar contas ao sair e entrar novamente no Antigravity.

---

### 5. [10/12–11/12] APIs Gratuitas para OpenCode / Routers (RunComputer, Sandbase, Discovery Intern-AI)
> **Autor(es):** KadimKrallik (10/12 19:04, 19:10), Ai CenteTr Admin (11/12 03:41), Mücahit (11/12 06:28, 06:48), Hüseyin D. (11/12 06:32, 06:49), Redi (digest 11/12 04:00) | **Status:** 🟢 Ativo (RunComputer/Sandbase) / 🟡 Instável (Discovery Intern-AI)

* **RunComputer (DeepSeek 4.1 Flash Free):**
  * Site: `https://runcomputer.id/dashboard#playground`
  * API: `https://api.runcomputer.id/v1`
  * Modelo: `deepseek-v4.1-flash-1017`
  * Configuração: Criar conta, gerar chave `rc_live` e definir `provider = rucomp`.
* **Sandbase (DeepSeek 4.1 Flash Free):**
  * Site: `https://www.sandbase.ai/models/deepseek/deepseek-v4.1-flash-free`
  * API: `https://api.sandbase.ai/v1`
  * Modelo: `deepseek/deepseek-v4.1-flash:free`
  * Configuração: Criar conta, gerar chave própria e definir `provider = sandbase`.
* **Discovery Intern-AI (GLM & DeepSeek — 50M/semana):**
  * Site: `https://discovery.intern-ai.org.cn/`
  * API: `https://discovery-api.intern-ai.org.cn/v1` (também citado sem esquema no digest: `discovery-api.intern-ai.org.cn/v1`)
  * Limite divulgado: **50M tokens semanais** gratuitos para GLM e DeepSeek.
  * **Problema relatado:** `Mücahit` (11/12 06:48) relatou que a chave fica dando erro ao tentar conectar no OpenCode; `Hüseyin D.` (11/12 06:49) sugeriu tentar via `9router` e alertou sobre riscos ao usar e-mail pessoal em sites aleatórios de API.

---

### 6. [10/12–11/12] Trials Gratuitos de Plataformas & Modelos (Capacities, SubQ.ai, GLM ZCode, Claude Duet)
* **Capacities Pro (14 dias sem cartão):** `мєѕυт` (10/12 03:30) e `TRKriptoCanavar` (10/12 06:12) divulgaram `https://app.capacities.io/` oferecendo 14 dias do plano Pro sem inserir cartão, com acesso a `Fable 5.2`, `Opus 5.5`, `Gemini 4 Neon`, `GPT 6.1 Sol` e conexão MCP para projetos locais (limites moderados).
* **SubQ.ai (4 dias ilimitado):** `SFCTN` (10/12 23:40) divulgou `https://subq.ai/` com modelo `subq-savant 1.4` (suposta janela de contexto de **4M**, ~2–3 pontos de diferença para Sonnet e GPT 6 Luna em benchmarks). Acesso gratuito por 4 dias sem limite.
* **GLM ZCode / GLM-5.4 Coding Plan (7 dias):** `Mamii` (10/12 11:42, 12:40) e `Vortex` (11/12 04:45) compartilharam `https://z.ai/landing-page/coding-plan/trial-card/C1I3FQ646F` — cartão de teste de 7 dias com cota renovada diariamente (estoque limitado). Dúvida de `SantanoGana` (10/12 12:35) sobre cancelamento respondida por `Mamii` com o link `https://t.me/kodu_group/30649/265385`.
* **Claude Duet (US$ 500 de crédito):** `ettfcs` (10/12 17:50), `Mustafa` (10/12 18:17, 18:22) e `Bex` (11/12 03:06, 03:08) confirmaram recebimento de US$ 500 de saldo bônus no **Claude Duet**. `Mustafa` relatou que apenas escrever *"selam"* consumiu **US$ 1,71** do saldo. `Bex` confirmou que o saldo é separado e exclusivo do Duet (não vale no Claude Code diretamente), embora `Furkan Ç` (11/12 03:14) tenha comentado que é possível conectar a conta no OpenCode sem banimento aparente.

---

## 🟢 Ferramentas Menores, Recursos, BINs & Macetes Práticos

### 🔗 Repositórios, Sites, Proxies & Serviços Gratuitos
| # | Nome / Domínio | URL | Finalidade | Observações / Status | Autor |
|---|----------------|-----|------------|----------------------|-------|
| 1 | `google-qr-sms-auto-helper` | `https://github.com/Dgkncn/google-qr-sms-auto-helper` | Auxiliar de QR/SMS Google | Compartilhado com dúvida se funciona (`❓`) | Pastalikek |
| 2 | `guvenlink.net` | `guvenlink.net` | Verificação SheerID com chaves | 3 chaves compartilhadas (`GL-FERLQ-ZVMQY-8LJQJ-TUWRV`, `GL-9CX53-BGDNW-DUEGU-9UMP2`, `GL-QXMDQ-E8986-BMHBE-JHMJB`); exige página limpa (`🟡`) | Altay, Kerem Erdoğdu, Ysn D. |
| 3 | `mailonay.net` | `mailonay.net` | Aprovação SheerID (~180 TL AI Pro) | Usado por `Mamii` para aprovação (`🟢`) | Mamii |
| 4 | `openchamber.dev` | `https://openchamber.dev/tr/` | Alternativa/evolução ao OpenCode | Baseado na infra do OpenCode, com mais recursos (`🟢`) | yeb, Zetsu |
| 5 | `lusive.xyz` | `lusive.xyz` | Compra barata de acesso Gemini | Recomendado por `deha` como opção barata (`❓`) | deha |
| 6 | `kimodo` (`nv-tlabs`) | `https://github.com/nv-tlabs/kimodo` | Geração de animações para jogos | Repositório da NVIDIA/nv-tlabs (`🟢`) | deha |
| 7 | `VideoTurko` | `VideoTurko github` `[incompleto no chat]` | Repo GitHub de geração de vídeo/TTS | Citado sem URL completa (`❓`) | Nuilas |
| 8 | `linux.do` (tópico Plus) | `https://linux.do/t/topic/3342992/10` | Fórum chinês com método de 1 mês grátis de Plus | Encontrado no X (`❓`) | deha |
| 9 | `accounts.google.com` (QR/Selfie) | `https://accounts.google.com/v3/signin/continue?plt=...` | Link de verificação gerado pelo `agy` | URL base gerada no terminal (`🟡`) | Okan |
| 10 | Post X (`_mohansolo`) | `https://x.com/_mohansolo/status/2130797063868965307?a=zCpo2tNz9xDnrt78m_0&s=19` | Referência compartilhada no chat | Sem contexto textual adicional no log (`❓`) | Zetsu |
| 11 | Post X (`LuminaBench`) | `https://x.com/LuminaBench/status/2131149456502358205` | Referência/benchmark compartilhado | Sem contexto textual adicional no log (`❓`) | Mamii |
| 12 | `TokenRouter` | — | Router gratuito de modelos/DeepSeek | `Enes Bey` gastou ~30 bilhões de tokens em 10 dias com 12 contas (~80 req/min/conta). `Kerelek Lele` relata TPS lento e rate limit leve (`🟡`) | Enes Bey, Kerelek Lele |
| 13 | `Kilo Gateway URL` | — | Proxy/CLI/IDE gratuito | Limite de ~200 req/hora ou diário; rotacionar IP se acabar (`🟡`) | Kerelek Lele |
| 14 | `Oracle Free Tier` | — | VPS gratuita (Ampere) | 2 OCPU, 12 GB RAM, 200 GB disco selecionando CPU **Ampere** (`Halil bb` via só 1 CPU/1 RAM; `Tavan Taban` citou falta de vaga por região; `Hüseyin D.` corrigiu info antiga de 24/4 para 12/2; `Nuilas` 11/12 08:07 citou limite de velocidade `50/50`) (`🟢`) | Halil bb, мєѕυт, Tavan Taban, Nuilas, Hüseyin D. |
| 15 | `Turkcell` (App) | — | Brinde gratuito (`plus`) na aba de presentes | Promoção no app da operadora (`🟢`) | F |
| 16 | `ACLIDE A` | — | Plataforma com modelos gratuitos | Citado no resumo Redi como opção com modelo gratuito (`❓`) | Kerelek (via resumo Redi) |
| 17 | `Venice` | — | Provedor pago de IA sem censura | Citado como alternativa paga sem censura (`🟢`) | Kerelek Lele |

### 💳 BINs, Trials & Promoções Compartilhadas
Nenhuma BIN de cartão de crédito reportada no período. *(Nota: a ocorrência `"bin tl"` em 10/12 16:35 por `Hüseyin D.` refere-se a "1.000 Liras Turcas" de cupom antigo do Trendyol, não a BIN bancária).*

### 🤖 Modelos, Provedores, Routers & Economia de Cota
* **Modelos & Codinomes citados:**
  * **Google / Antigravity:** `Gemini 4 Neon` (`Neon`, `Neon Medium`, `Neon Low`), `Hy4` / `Hydrogen`, `Karbon` (bloqueado na web para `Ysn D.`, ativo no Antigravity).
  * **Anthropic / Claude:** `Opus 5.5`, `Sonnet`, `Next`, `Mythos`.
  * **OpenAI:** `GPT 6.1 Sol`, `GPT 6.2`, `GPT 6.3` (previsto para 1–2 dias, `deha` 11/12 06:54), `GPT 6 Luna`.
  * **Outros:** `Fable 5.2` (usado como agente orquestrador por `Furkan`, e listado como ilimitado junto com `Infinall`, `Opus` e `Astra` no resumo do `Redi`), `DeepSeek` (`deepseek-v4.1-flash-1017`, `deepseek/deepseek-v4.1-flash:free`), `Qwen 4` (local sem censura, `Aydın`), `Qwene Happywan` (gera vídeos de até 45s, `yeb`), `Muse` (elogiado por velocidade e memória por `Ai CenteTr Admin`), `GLM-5.4`, `subq-savant 1.4`, `Bilge` (IA turca baseada no Gemma treinada em turco, pede cartão segundo `Kerelek Lele`), `Space Bunny`, `MaiCode 2.1`, `Grok` (`grok-fast`, `grok-auto`, `grok-expert`, `grok-heavy`, `grok-build`).
* **Harnesses, Routers, Ferramentas & CLI:** `Antigravity` (`agy`), `OpenCode` (fechou API no free tier, funciona só no próprio harness — `Bayram` 10/12 10:49), `OpenChamber`, `T3 Code` (usa ACP oficial do Google; `Ömer (via resumo Redi)` 10/12 08:33 relatou 3 dias sem problemas), `Goat`, `Jcode` (CLI de baixo consumo de RAM), `Pi harness` (`Eärendil ✨️` 10/12 02:49 — compatível com Schemas do Google), `Cline`, `Omniroute`, `9router`, `Liftgate` (usa Antigravity CLI por trás e converte em API — `Ömer (via resumo Redi)` 10/12 08:33; sem banimentos segundo `Mamii`), `Duck proxy`, `Omo` / `OMP` (no Ultra, OMP tem cota separada do Antigravity — `F` 10/12 09:19), `AI Studio` (limites separados para `Neon` e `Hy4`, sem tool calling como Antigravity — `Hüseyin D.` & `Zetsu` 10/12 15:21; no modo agent divide tarefas, pesquisa e inspeciona — `Hüseyin (via resumo Redi)` 10/12 08:33), `Nvidia` APIs gratuitas, `openclaw` / `hermes` (citados por `Bekir Arslan` 10/12 18:03 em busca de APIs pagas), `avenox` / `hindsight` (`F` 10/12 18:47 testando o "cérebro do avenox" e planejando subir `hindsight` em servidor), `Manus` (citado por `yeb` 10/12 15:44), `Tauri 2` / Rust (`CYBER NİETZSCHE` & `Zetsu` 10/12 18:03 — migração de Electron para menor uso de RAM), `Tripo AI` / `Blender` (modelos 3D), `REA` (método/engenharia reversa citado para sites e APKs).
* **Dicas de Economia, Uso & Bypass de Censura:**
  * **Pasta compartilhada (`buildtools`):** `𑲭PoyrazBaki` (10/12 08:29) orienta instalar dependências comuns em uma pasta única (`buildtools`) para evitar que os agentes reinstalem tudo em cada projeto.
  * **Orquestração híbrida e econômica:** Usar `Neon Low`, `DeepSeek` ou modelos gratuitos para sub-tarefas e reservar modelos caros para o orquestrador (`Kerelek Lele` 10/12 15:04; `Ss` 11/12 03:48 usando Claude como "cérebro" e Gemini `Neon` como ferramenta; `deha` 11/12 03:52 recomendando `orchestrator`).
  * **API Key do Antigravity como free tier embutido:** `Zetsu (via resumo Redi)` (10/12 08:33) relatou extrair API key do Antigravity para embutir em projetos como free tier (e usar o Gemini diariamente para limpar/organizar discos sem problemas).
  * **Bypass de censura & Jailbreak:** `Aydın` (10/12 08:50, 09:02) sugere criar o rascunho em modelo local sem censura (`Qwen 4`) ou pedir ao modelo local um `.md` de instrução antes de enviar ao Antigravity. `Kerelek Lele` (10/12 14:57) citou o prompt de jailbreak **`Freddy`** (texto do prompt não incluído no log).
  * **Tática não detalhada (1 mês grátis):** `Ozz` (11/12 07:28) afirmou existir tática para usar qualquer modelo grátis por 1 mês, sem compartilhar passos (`❓ Não confirmado`).

### 🧩 Configs, Scripts, Prompts & Schemas Vazados
Nenhum config, script completo ou system prompt foi compartilhado diretamente em bloco de código no período (apenas o nome do script `开通Pro试用叠加.bat` no método MuMu Emulator e chaves de ativação SheerID no `guvenlink.net`).

---

## ⚠️ Alertas do Período, Segurança & Bugs

> [!WARNING]
> **Aumentos de Preço, Quedas de Cota & Downgrades:**
> * **Downgrade silencioso no Google AI Pro:** Contas gratuitas/sem pagamento estão caindo para comportamento de *Trial/Student* (`Hydrogen` apenas, sem `Neon`) mesmo exibindo "Pro" no painel (`𑲭PoyrazBaki` 10/12 06:10, 06:16; `Kerem Erdoğdu` 10/12 09:27). `W3bayzes` (10/12 19:32) também notou redução nos limites do AI Pro.
> * **Revogação em massa do Google AI Ultra:** Contas do método Ultra canceladas após 3–7 dias (`W3bayzes`, `Arda`, `Lexi Apps`, `hypnas`).
> * **OpenCode Free Tier:** API externa fechada no plano gratuito; uso restrito ao harness oficial (`Bayram` 10/12 10:49).
> * **Impostos no Claude ($100):** `TRKriptoCanavar` (11/12 07:48, 08:02) relatou cobrança de US$ 20 de imposto (+ taxas chegando a ~US$ 137 / 7k TL). `Lexi Apps` sugeriu alterar o país para Zimbábue para evitar imposto.

> [!CAUTION]
> **Riscos de Banimento, Detecção & Segurança:**
> * **Detecção de Proxy / Ferramentas 3ªs no Antigravity:** `Eärendil ✨️` (10/12 02:50) teve o serviço Antigravity **desativado em 6 contas** por uso do **Omniroute**. `Mamii` (10/12 12:43) e `Okan` (10/12 12:44) relataram banimentos com **OpenCodex** e **Pigea** (segundo Okan, *"não há perdão na 2ª vez"*).
> * **Segurança em APIs de terceiros:** `Hüseyin D.` (11/12 06:49) alertou para não usar e-mail principal em sites aleatórios de API gratuita (como `discovery.intern-ai.org.cn`).
> * **Erro de IP/API Key:** `Only` (10/12 13:36) recebeu `Forbidden. (request id: 20261210163522932993031kA1LBQCn)`; `Kerelek Lele` (10/12 13:45) explicou que API key permanente exige IP fixo (máximo 30 dias sem IP fixo).
> * **Atualização de segurança (`Microsoft IIS`):** `dex (via resumo Redi)` (10/12 08:33) alertou que usuários de `Microsoft IIS` (escrito `Microsoft ISS` no chat) precisam atualizar.
> * **Alcance no YouTube com rótulo de IA:** `Tavan (via resumo Redi)` (10/12 08:33) relatou que visualizações estagnam e caem ainda mais ao aplicar a tag de conteúdo gerado por IA.

> [!IMPORTANT]
> **Bugs, Consumo Anômalo & Comportamento dos Modelos:**
> * **Consumo extremo de dados no OpenCode Mobile:** `yeb` (10/12 05:56, 06:16) e `mustafaa` (10/12 07:07) relataram consumo anômalo de dados móveis (1 GB em 10–15 minutos em certos casos).
> * **Consumo inflado de tokens/contexto:** `Özel Hesap` (10/12 11:23, 11:29) relatou que o ChatGPT estende tarefas simples para consumir até 30% da cota de 5h mesmo em chats novos. `mustafaa` (10/12 15:33) alertou que pedir ao modelo para gerar/visualizar imagens do que fez gasta muito limite. `Volkan Sürme` (11/12 06:16) relatou lotação rápida de contexto no Cline.
> * **Degradação de modelos:** `deha` (11/12 07:05), `kate` (11/12 06:03) e `ettfcs` (11/12 07:19) relataram queda acentuada de inteligência no `Opus 5.5` e `Mythos`.
> * **Antigravity pedindo confirmação contínua:** `Okan` (10/12 17:36, 17:41) relatou que, após a última atualização, o Antigravity continua pedindo confirmação mesmo no modo `Turbo`.
> * **Erro de conexão no OpenCode Desktop:** `Survey Code` (11/12 05:44, 07:05, 07:13) relatou `ECONNREFUSED: Unable to connect. Is the computer able to access the url?` sem solução apresentada no chat.

---

## 🔍 Auditoria de Cobertura (Anti-Omissão)
* **Total de URLs/endpoints únicos detectados no log:** 29 (26 URLs explícitas únicas + 3 domínios citados apenas sem esquema: `guvenlink.net`, `mailonay.net`, `lusive.xyz`; além de 2 menções sem esquema no resumo Redi que duplicam URLs já contabilizadas: `SubQ.ai` e `discovery-api.intern-ai.org.cn/v1`) — **Incluídas no relatório:** 29 (27 nas seções técnicas + 2 descartes off-topic listados abaixo)
* **URLs descartadas por serem puramente off-topic/sociais:**
  * `https://vt.tiktok.com/ZSGLvxTt3/` (10/12 10:09 `yeb`) — Link de vídeo do TikTok postado apenas para perguntar como identificar se um vídeo foi gerado por IA (sem ferramenta/método técnico associado).
  * `https://vt.tiktok.com/ZSGFFFTvK/` (10/12 16:18 `SantanoGana`) — Link de vídeo do TikTok sem contexto técnico no log.
* **Trechos inconclusivos / ambíguos / incompletos:**
  * `VideoTurko github` (11/12 04:27 `Nuilas`) — Citado apenas pelo nome sem URL completa (`[incompleto no chat]`).
  * `https://x.com/_mohansolo/status/2130797063868965307?a=zCpo2tNz9xDnrt78m_0&s=19` (10/12 10:47 `Zetsu`) e `https://x.com/LuminaBench/status/2131149456502358205` (10/12 19:23 `Mamii`) — Links compartilhados no chat sem descrição textual do conteúdo no export.
