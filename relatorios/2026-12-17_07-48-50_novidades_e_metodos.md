# ⚡ Panorama de Novidades, Métodos & IA

> **Arquivo Analisado:** `historico.md` | **Cobertura:** 2026-12-16 08:06:30 a 2026-12-17 07:45:10 | **Linhas/Msgs:** 652 linhas (650 mensagens datadas) | **Idioma Original:** Turco (`tr`) → PT-BR

### 📋 Resumo Executivo & Destaques
* **Unificação de Cotas ChatGPT Web + Codex (`OpenAI`):** Cotas da interface web e do Codex foram unificadas oficialmente (`shared usage limits`), com relatos de alto consumo em pensamento elevado (`GPT 6.2 Instant`) e aumento de *flags*/banimentos de contas (`A-ow` via Redi, `F`, `-_-`, `Enes`, `Checkmate`).
* **Ecossistema Google / Gemini / Antigravity (`Titanium`, `6.3 Astra`, `Neon`, `Carbon`):** Surgiu menção ao modelo de cibersegurança `Titanium` (restrito/não disponível no Antigravity), enquanto contas `Google Pro` começaram a ser rebaixadas para `Starter` (`Pastalikek`, 17/12) e o método do plano `Ultra` via e-SIM (`0,10 TL` / `$0,1`) foi encerrado (`kapandı`) em 16/12. Há alerta crítico de banimento da conta Google inteira ao enviar instruções externas para o Antigravity via Claude Code/Codex fora de apps autorizados (`Checkmate`), com relatos divergentes de membros que usam subagentes sem bloqueio (`Marketing`, `Banshee`).
* **Magnitude (`magnitude.dev` — IA Local Híbrida GPU + RAM + SSD):** Destaque open-source e offline com ~21k estrelas no GitHub que combina GPU, RAM e SSD para rodar modelos massivos localmente (`180B Qwen 3.8 Flash Next` a `79 token/s` e `552B DeepSeek V4.1 Flash` a `15 token/s` em `RTX 3090 + 64GB RAM`), integrando-se a Claude Code, Codex, Cline, OpenCode, Hermes e OpenClaw (`Hayro`, 17/12).
* **Mixium (Mobile Android) + OpenCode + `DeepSeek Flash 4.1 1214 Uncensored`:** App leve para Android visto como alternativa móvel ao Codex, com suporte a chaves de API externas e modelos sem censura. Membros descobriram que pegar a API key do OpenCode em *configurações da conta* evita o esgotamento instantâneo de cota que ocorre com a chave da tela inicial (`Ai Center Admin`, `Kerelek Lele`, `Eta`).
* **Ferramentas, Gateways & Modelos Locais:** Lançamento do `OpenCode-TPS-Meter` (`Checkmate`), uso contínuo de `TokenRouter` (`tokenrouter.com/v1`), `Token Harbor`, `Sandbase` e `Kilo Gateway URL` como alternativas de cota, além de setup local com `Qwen3-14B (Abliterated GGUF)` + `llama.cpp (:8091)` + speculative decoding (`Qwen3-0.6B-IQ4_XS`) atingindo `~85 tok/s` em `RTX 3060 12 GB` (`Syrox`).

### 🗂️ Índice Rápido de Itens Extraídos
| # | Data/Hora | Item / Ferramenta / Método | Categoria | Status | Autor(es) |
|---|-----------|----------------------------|-----------|--------|-----------|
| 1 | 17/12 02:34 | Magnitude (`magnitude.dev`) — IA Local GPU+RAM+SSD | IA Local / Harness | 🟢 Ativo / Confirmado | Hayro |
| 2 | 16/12 14:19 | Mixium (APK Android) + DeepSeek Flash 4.1 1214 Uncensored | Cliente Mobile / API | 🟢 Ativo / Confirmado | Ai Center Admin, Kerelek Lele, By, Bayram, Eta |
| 3 | 16/12 16:05 | Workaround de API Key do OpenCode (Configurações vs. Tela Inicial) | Cota / API | 🟡 Instável / Parcial / Exige Workaround | Ai Center Admin, Eta, Kerelek Lele |
| 4 | 16/12 11:15 / 17/12 05:00 | Unificação de Cotas ChatGPT Web + Codex & Limites GPT 6.2 | Cota / Política | 🟢 Ativo / Confirmado | A-ow (via Redi), -_-, F, Enes, By |
| 5 | 16/12 10:59 / 17/12 06:20 | Google Ultra (e-SIM `0,10 TL`) & Downgrade Google Pro → Starter | Método / Assinatura | 🔴 Morto / Patchado / Cancelado (e-SIM) / ⚠️ Pro→Starter | Aybars, Mamii, deha, Pastalikek, 1A1VV1 |
| 6 | 16/12 15:31 | Google Pro Estudante via SheerID + `mailonay.net` | Método / Verificação | 🟡 Instável / Parcial / Exige Workaround | Mamii, Kerem Erdoğdu, BB |
| 7 | 16/12 18:19 | Risco de Banimento Google ao Orquestrar Antigravity (AGY) Externamente | Segurança / Ban | ❓ Não confirmado / Em debate | Checkmate, Zetsu, Marketing, Aybars, Banshee |
| 8 | 16/12 13:03 | Novos Modelos Google/IA (`Titanium`, `6.3 Astra`, `Neon`, `Carbon`, `6.2 Sol`) | Modelos de IA | 🟢 Ativo / Confirmado (exceto Titanium restrito) | Mamii, kate, Jasberr, Ai Center Admin, Arda (via Redi), Zetsu |
| 9 | 16/12 10:02 | `OpenCode-TPS-Meter` (Medidor de TPS para OpenChamber/OpenCode) | Ferramenta / Open Source | 🟢 Ativo / Confirmado | Checkmate |
| 10 | 16/12 08:06 / 18:06 | `tokenrouter.com/v1` (30D DeepSeek v4.1 f / GLM 5.3 f) & Gateways Alternativos | Router / API Gratuita | 🟡 Instável / Parcial / Exige Workaround | мєѕυт (via Redi), 𑲭PoyrazBaki, Kerelek Lele |
| 11 | 16/12 15:11 | Técnica `/btw` + `Hydrogen` & Reescrita de Prompt para Contorno de Recusas | Prompting / Jailbreak | 🟡 Instável / Parcial / Exige Workaround | Google Pro Doğrulama, deha, 𑲭PoyrazBaki |
| 12 | 17/12 03:58 | Setup Local `Qwen3-14B Abliterated` + `llama.cpp (:8091)` + Speculative Decoding | IA Local / GGUF | 🟢 Ativo / Confirmado | Syrox, Aşık Akyüz, Tavan Taban, мєѕυт |
| 13 | 16/12 08:10 | Skydive (Open Source) | Ferramenta / App | 🔴 Morto / Patchado / Cancelado (não funcionou no teste) | SAMUELVANUNU, мєѕυт, Halil bb |
| 14 | 16/12 09:17 / 22:29 | Harnesses & Ecossistema (`DamnDots`, `MetaSwarm`, `T3 code`, `Hermes` mobile, `TestSprite`) | Harnesses / Agentes | 🟢 Ativo / Confirmado | Mamii, Nuilas, Erdal Küçük, Checkmate, Eta, Ömer (via Redi) |
| 15 | 16/12 13:34 / 17/12 03:51 | Recursos 3D (`Grab3D`, `Tripo`, `Hunyuan3D-2mv`, `Trellis.2`, `Miora Design`) | Modelagem 3D / IA | 🟢 Ativo / Confirmado | Dinodip @Dinodip, Jasberr, Harmon, Mamii |
| 16 | 16/12 09:22 / 13:36 | VPN VLESS (IP trick OpenCode) & V2Ray / Shadowsocks para Internet Móvel/Wi-Fi | Rede / Proxy / VPN | 🟢 Ativo / Confirmado | Harmon, Checkmate, Mamii, Tavan Taban |
| 17 | 16/12 13:58 | Scraping `uskopazar.com` (Knight Online — bloqueio 429/439) | Scraping / Dados | ❓ Não confirmado / Em debate | Volkan Sürme |
| 18 | 16/12 22:33 | Economia de Contexto no `Claude.ai` Web (Arquivos `.md` / Novo Chat) | Boas Práticas / Cota | 🟢 Ativo / Confirmado | Ömer Faruk Yılmaz, Zetsu |

---

## 🔴 Novidades Mais Importantes & Métodos Principais

### 1. [17/12] Magnitude (`magnitude.dev`) — Execução Local Híbrida (GPU + RAM + SSD)
> **Autor(es):** Hayro (17/12 02:34) | **Link/Repo:** https://magnitude.dev/ (href no log: `https://magnitude.dev/?utm_source=chatgpt.com`) · https://github.com/magnitudedev/magnitude (href no log: `https://github.com/magnitudedev/magnitude?utm_source=chatgpt.com`) | **Status:** 🟢 Ativo / Confirmado | **Endpoint/Plataforma:** Local (Offline) / GitHub (~21k stars)

* **Contexto & Funcionamento:** Ferramenta open-source e offline que utiliza **GPU + RAM + SSD em conjunto** para rodar modelos de IA grandes localmente quando o hardware isolado não comportaria. O sistema analisa o hardware da máquina, identifica o modelo compatível, faz o download e aplica otimizações automáticas.
* **Passo a Passo / Instalação / Configuração:**
  * Não foram compartilhados comandos de terminal no chat; o autor indicou conexão direta com os principais harnesses: `Claude Code`, `Codex`, `Cline`, `OpenCode`, `Hermes` e `OpenClaw`.
  * Em post separado no chat (PDF de 7 páginas não incluído no export de texto), o autor comparou alternativas (`Ollama`, `LM Studio`, `llama.cpp`, `MLX-LM` e `vLLM`), custos na Holanda (energia e TCO em 3 anos com consumo hipotético) e hardware (`RTX 4070 Ti Super`, `RTX 3090`, `Mac mini M5 Pro`, `RTX 5090` e `DGX Spark`).
* **Parâmetros, Modelos, Limites & Requisitos:**
  * **Benchmarks oficiais citados para `RTX 3090 + 64GB RAM`:**
    * `180B Qwen 3.8 Flash Next`: `79 token/s`
    * `552B DeepSeek V4.1 Flash`: `15 token/s`
  * Sem custo de API ou cota de uso; suporta modelos *abliterated*/uncensored.
  * **Limitação explícita:** `Kimi` ainda não é suportado (*"Kimi henuz desteklenmiyor"*).
* **Observações, Workarounds & Contrapontos do Chat:** O autor frisou que não inventou estimativa de velocidade para `RTX 4070 Ti Super` por falta de benchmark verificado e pretende testá-la em breve.

---

### 2. [16/12] Mixium (App Android) + OpenCode + `DeepSeek Flash 4.1 1214 Uncensored`
> **Autor(es):** Ai Center Admin (16/12 14:19, 16:04, 16:08, 16:59, 17:02, 17:27, 17:37–17:38, 17:55), Eta (16/12 14:16, 16:04–16:06), By (16/12 17:20–17:30), Bayram (16/12 17:18–17:29, 17:53–17:59, 18:03), Volkan Sürme (16/12 17:21–17:22), Halil bb (16/12 17:37), Kerelek Lele (16/12 17:59–18:03), Zetsu (16/12 18:00–18:06), мєѕυт (17/12 02:50), Redi (resumo 16/12 18:04) | **Link/Repo:** Canal na bio de `Ai Center Admin` `[URL exata não exibida no export]` | **Status:** 🟢 Ativo / Confirmado (app) / 🟡 Workaround de API key | **Endpoint/Plataforma:** Android APK + API OpenCode

* **Contexto & Funcionamento:** O `Mixium` é um cliente móvel para Android descrito por `Kerelek Lele` como alternativa leve ao Codex no celular, com baixo consumo de RAM e armazenamento, memória integrada e suporte a chaves de API externas. Ao conectar uma chave do `OpenCode`, libera modelos gratuitos e sem censura — com destaque para `DeepSeek Flash 4.1 1214 uncensored` (também citado como `deepseek flash4.1 1214`) e `Muse ember` (citado por não enrolar nas tarefas).
* **Passo a Passo / Instalação / Configuração:**
  1. Baixar o APK oficial pelo canal indicado na bio de `Ai Center Admin` (atentar a cópias falsas: `Ai Center Admin` alertou às 14:18 contra uma cópia que não vale a pena testar).
  2. Gerar/obter uma API key no `OpenCode`.
  3. **Macete crítico de API Key (`Ai Center Admin`, 16/12 17:38):** Pegar a chave na seção **Configurações da Conta (*hesap ayarları*)** do OpenCode em vez da chave exibida na tela inicial (*ana ekran*), pois a da tela inicial estoura o limite imediatamente.
  4. Quando o limite acabar, inserir uma nova API key do OpenCode para zerar o limite (`Ai Center Admin` 16:05, `Eta` 16:06).
* **Parâmetros, Modelos, Limites & Requisitos:**
  * Modelos citados: `DeepSeek Flash 4.1 1214 uncensored`, `Muse ember`.
  * Controle de acesso de arquivos no Android: permite limitar a pasta visível pelo modelo. Se o usuário liberar `Storage/ emulated/0`, o modelo acessa arquivos pessoais ali contidos, mas não consegue ler dados internos de apps bancários (`Bayram`, 16/12 17:25).
* **Observações, Workarounds & Contrapontos do Chat:**
  * **Bug de UI:** `Bayram` (16/12 17:29) enfrentou travamento de interface onde limpar o cache (*chace*) não resolveu; `By` (17:30) resolveu clicando no botão de sair (*çıkış*) no topo e entrando novamente.
  * **Versão antiga:** `Bayram` (16/12 17:56) precisou atualizar o app porque uma versão antiga não exibia os modelos corretamente.
  * **Licença / Anti-RE:** `Halil bb` (17:37) cogitou modificar o APK para extrair as APIs, mas `Bayram` (18:03) alertou que 2 arquivos `.txt` internos no APK trazem termos de licença proibindo engenharia reversa.
  * **Escopo da ausência de censura:** Aviso oficial no app (transcrito por `Ai Center Admin`, 17:27) informa que os modelos são sem filtro apenas para fins de software/programação, vetando uso para "fantasias sujas". `By` (17:23) notou que o modelo age de forma direta sem "personalidade" típica de jailbreak; `Kerelek Lele` (18:03) iniciou testes combinando `prime loracode` com `Mixium`.

---

### 3. [16/12 – 17/12] Unificação de Cotas ChatGPT Web + Codex & Mudanças no GPT
> **Autor(es):** A-ow (via Redi 16/12 11:15), Checkmate (16/12 13:37), F (16/12 15:24, 15:39, 15:42), Mamii (16/12 15:47), Aybars (16/12 19:29), -_- (17/12 04:57, 05:00, 05:37), Enes (17/12 05:36, 05:58–06:06), By (17/12 06:03) | **Link/Repo:** https://help.openai.com/tr-tr/articles/20001625-understanding-chatgpt-and-codex-shared-usage-limits | **Status:** 🟢 Ativo / Confirmado (mudança oficial em vigor) | **Endpoint/Plataforma:** OpenAI (ChatGPT Web + Codex)

* **Contexto & Funcionamento:** A OpenAI unificou os limites de uso entre ChatGPT Web e Codex (*shared usage limits*), impactando quem conectava o desktop à interface web ou alternava entre os dois para estender o uso.
* **Parâmetros, Modelos, Limites & Requisitos:**
  * `GPT 6.2 Instant`: segundo `A-ow` (via `Redi`, 16/12 11:15), rodar código Python ou ambiente virtual dentro do chat consome cota diretamente, e o modo de pensamento alto (*yüksek düşünme*) consumiu **~20% da cota em 1 minuto**.
  * `Enes` (17/12 05:36, 05:58) afirmou estar pensando em cancelar o ChatGPT após notar a unificação; ao perguntar se o Claude também compartilha cota com a web, `By` (06:03) confirmou que sim.
* **Observações, Workarounds & Contrapontos do Chat:**
  * `F` (16/12 15:42) perguntou se trocar sua conta GPT própria por uma conta `k12` no Codex mantém o histórico local; `Mamii` (15:47) alertou que `k12` pode entregar modelo falso (*"k12 fake model olabilir"*).
  * `Checkmate` (16/12 13:37) alertou sobre aumento frequente de *flags* e banimentos no GPT; `Aybars` (16/12 19:29) confirmou ter sofrido banimento de conta no GPT recentemente, mas relatou que a conta foi reaberta depois.

---

### 4. [16/12 – 17/12] Ecossistema Google / Gemini / Antigravity: `Titanium`, `6.3 Astra`, `Neon`, `Carbon`, Fim do Método Ultra e-SIM & Risco de Banimento
> **Autor(es):** Mamii, Aybars, 𝐀𝐊𝐑𝐄𝐏, Ai Center Admin, F, kate, Jasberr, Kerelek Lele, 1A1VV1, Tavan Taban, Pastalikek, Checkmate, Zetsu, Marketing, Banshee, Arda (via Redi), Toygar (via Redi), Kerem Erdoğdu, BB, мєѕυт, deha, IG/FB Meta Partner, Hasan Y | **Link/Repo:** https://x.com/bebuu_ai/status/2132850151022633170 · https://x.com/OfficialLoganK/status/2133291819282886742 · https://t.co/UxCBHfcTkM · https://sahilkent-oyun-mag6.netlify.app/ | **Status:** 🔴 Morto (método Ultra e-SIM) / 🟡 Instável (Pro estudante / `mailonay.net`) / ❓ Em debate (banimento AGY) | **Endpoint/Plataforma:** Google AI / Gemini / Antigravity (AGY) / SheerID (`mailonay.net`)

* **Contexto & Funcionamento:**
  1. **Novos Modelos & Comportamento:**
     * **`Titanium`:** Citado a partir das 13:03 de 16/12 (`Mamii`, `kate`, `Ai Center Admin`, `Jasberr`) como modelo focado em cibersegurança / engenharia reversa (comparado ao `Mythos`). **Não aparece no Antigravity** e, segundo os membros, deve ficar restrito a pesquisadores de segurança e instituições (como teria ocorrido com `kripton`), sem previsão de liberação ampla no plano Pro.
     * **`Gemini 4 Neon` & `6.3 Astra`:** `Mamii` (via `Redi`, 16/12 11:15) informou que `Gemini 4 Neon Extra High` consome **26% da cota semanal** em uma janela de 5 horas, recomendando usar `6.3 Astra` e `Neon High`. `Zetsu` (16/12 18:08) destacou que `6.3 Astra` é mais barato que `6.2 Sol`. Já `F` (16/12 17:52–17:53) relatou regressão no `Neon` durante pesquisas (passou a repetir os mesmos prompts em vez de seguir o prompt inicial).
     * **`Carbon` & Gemini Team:** `Arda` (via `Redi`, 16/12 11:15) informou que o Gemini Team recebeu suporte ao Antigravity e que o `Carbon` já aparece na Gemini Web (embora seu *swarm* modificado no Codex tenha superado o do Antigravity). `IG/FB Meta Partner` (via `Redi`, 16/12 11:15) elogiou o `Carbon` com jailbreak (citando que conseguiu gerar até na Dreamina AI), mas depois (19:16) observou que está lento e com falhas na divisão de tarefas.
  2. **Método Ultra via e-SIM (`0,10 TL` / `$0,1`) — 🔴 Encerrado (`bitti method`):**
     * `Aybars` (16/12 10:59–11:01, 12:30–12:38) e `Tavan Taban` (14:20) comentaram terem pegado o plano Ultra de `30TB` por `0,10 TL` (`0.1 dolar`) usando método de e-SIM (com apoio de `Mamii`), acreditando que o Google não baniria esse tipo de compra.
     * Às **11:13 de 16/12**, `Mamii` comunicou que **o método acabou (`bitti method`)**, confirmado também por `мєѕυт` (12:15) e `Aybars` (12:38).
     * Sobre os limites de quem já possuía Ultra: `1A1VV1` (14:08, 16:02) relatou 5h contínuas chegando a 80% do limite de 5h (e gerou o jogo em `https://sahilkent-oyun-mag6.netlify.app/` usando <10% do limite horário); já `Mamii` (12:09–12:18) criticou que o limite do Ultra (supostamente `20x`) está baixo e que o do Pro cai ainda mais rápido.
  3. **Google Pro Estudante via `mailonay.net` (SheerID) & Downgrades:**
     * `Mamii` (16/12 11:13, 15:31, 15:52–15:57) afirmou que os planos Pro de estudante continuavam de pé e explicou o fluxo para `BB`: enviar o link do SheerID diretamente para `mailonay.net` para aprovação automática (sem preencher dados da universidade manualmente; às vezes retorna erro antes de aprovar, testado 5–6 dias antes).
     * ⚠️ **Mudança crítica em 17/12 06:20:** `Pastalikek` alertou que **o Google rebaixou contas Pro para Starter** (*"Google proları startera düşürmüş"*).
  4. **Alerta de Banimento ao Orquestrar Antigravity (AGY) Externamente:**
     * `Checkmate` (16/12 18:19–18:50) advertiu para **não enviar tarefas ao Antigravity a partir de agentes externos** (como Claude Code ou Codex delegando backend/testes ao agente `Neon` no AGY), alegando que o Google estaria aplicando **banimento em toda a conta Google** (não apenas no AGY), exceto em integrações explicitamente autorizadas como `t3code`.
     * **Contrapontos:** `Marketing` (18:33) afirmou rodar Claude como cérebro + subagentes Gemini, Codex, DeepSeek e OpenRouter (7–8 modelos) sem problemas; `Aybars` (18:41) disse ter tomado apenas ban no AGY que foi revertido; `Banshee` (22:09) corroborou que ele e amigos usam `Neon` como subagente sem ban, atribuindo fechamentos de conta apenas a quem expõe a assinatura Pro diretamente como API (para o qual citou existir método "safe" compartilhado por `@mamiis0` no canal de métodos).

---

### 5. [16/12] `OpenCode-TPS-Meter` — Medidor de Tokens/Seg em Tempo Real
> **Autor(es):** Checkmate (16/12 10:02; via Redi 11:15) | **Link/Repo:** https://github.com/satriyaa67/OpenCode-TPS-Meter | **Status:** 🟢 Ativo / Confirmado | **Endpoint/Plataforma:** GitHub (Windows / macOS / Linux)

* **Contexto & Funcionamento:** Ferramenta open-source desenvolvida por `Checkmate` para medir tokens por segundo (`TPS`) em tempo real no `OpenChamber` e `OpenCode`, compatível com Windows, macOS e Linux. O autor marcou `@smesut @harmondev @mamiis0 @omergn` pedindo feedback e estrelas no repositório.

---

### 6. [16/12] Routers & Gateways Gratuitos de API (`tokenrouter.com/v1` e Alternativas)
> **Autor(es):** 𑲭PoyrazBaki (16/12 08:06), мєѕυт (16/12 08:18; via Redi 11:15), Kerelek Lele (16/12 18:06–18:07), yeb (17/12 06:43) | **Link/Repo:** `tokenrouter.com/v1` | **Status:** 🟡 Instável / Parcial / Exige Workaround | **Endpoint/Plataforma:** `tokenrouter.com/v1`

* **Contexto & Funcionamento:**
  * `мєѕυт` (via `Redi`, 16/12 11:15) compartilhou o endpoint `tokenrouter.com/v1` + API key para farm ilimitado 30D gratuito de `DeepSeek v4.1 f` e `GLM 5.3 f` (em 08:18, porém, `мєѕυт` ressalvou que viu um anúncio dizendo que a campanha continuava e ainda não havia testado).
  * `Kerelek Lele` (16/12 18:06), diante dos limites ruins no OpenCode, recomendou usar em conjunto: **`TokenRouter`**, **`Token Harbor`**, **`Sandbase`** e **`Kilo Gateway URL`** (mencionando já ter postado no canal de métodos).
  * Em 17/12 06:43, `yeb` perguntou se existe algum comparador estilo "Akakçe" que liste provedores com mais tokens gratuitos sem cartão de crédito (*kk olmadan*), sem resposta registrada até o fim do log.

---

### 7. [17/12] Setup Local com `Qwen3-14B (Abliterated GGUF)` + `llama.cpp (:8091)` + Speculative Decoding
> **Autor(es):** Syrox (17/12 03:58, 04:02, 04:04), Aşık Akyüz (17/12 04:01–04:04, 04:36), мєѕυт (17/12 04:52, 05:12), Tavan Taban (17/12 04:56–04:57) | **Link/Repo:** Não informado | **Status:** 🟢 Ativo / Confirmado | **Endpoint/Plataforma:** Local `llama.cpp (:8091)`

* **Contexto & Funcionamento:** Em resposta à busca por modelos locais sem censura (`Aşık Akyüz`, 02:35), `Syrox` detalhou sua configuração de produção local para tarefas normalmente bloqueadas (como cheats/hacks).
* **Parâmetros, Modelos, Limites & Requisitos:**
  * **Modelo principal:** `Qwen3-14B` (versão `Abliterated / sansürsüz GGUF`; base Alibaba `Qwen3-14B` de 29/04/2025, licença Apache 2.0).
  * **Engine & Porta:** `llama.cpp` na porta `:8091`.
  * **Speculative Decoding:** Ativado com modelo draft `Qwen3-0.6B-IQ4_XS`.
  * **Configuração & Desempenho:** `16K` context, `q8_0` KV cache → **`~85 tok/sn`** em `RTX 3060 12 GB VRAM`.
* **Observações, Workarounds & Contrapontos do Chat:**
  * `Aşık Akyüz` (04:01–04:04) está rodando `Qwen3-Coder 30B` em um VDS sem placa de vídeo (CPU), planejando testar até `64K` de contexto. `Syrox` (04:02) relatou que variantes MoE (`30B`/`35B`) com `32 GB RAM` sem GPU robusta (>12 GB VRAM) ficam lentas.
  * Para setup `16+16 GB VRAM` (`32 GB`, consultado por `мєѕυт` às 04:52), `Tavan Taban` (04:56–04:57) recomendou `Qwen4` (`30B` ou `80B` MoE com `10B` parâmetros ativos).
  * `мєѕυт` (05:12) cogita subir um modelo sob demanda no **Kaggle** (ligar apenas na hora do uso e desligar depois).

---

### 8. [16/12] Técnica `/btw` + `Hydrogen` & Contorno de Recusas (Prompt Engineering / Jailbreak)
> **Autor(es):** Google Pro Doğrulama (16/12 15:11; via Redi 18:04), deha (16/12 15:03–15:12), 𑲭PoyrazBaki (16/12 16:47–16:51), Bayram (16/12 16:25), Warzenn (via Redi 16/12 11:15), Checkmate (16/12 16:19), APT28 (16/12 13:35, 13:38, 15:03), St. Jesus³⁹⁸ (16/12 20:32), Banshee (16/12 22:07) | **Link/Repo:** Não informado | **Status:** 🟡 Instável / Parcial / Exige Workaround | **Endpoint/Plataforma:** Harnesses (`Hydrogen`, `OpenCode`, `OMP`, `River AI`)

* **Contexto & Funcionamento:**
  * **Técnica `/btw` (`Google Pro Doğrulama`):** Enquanto uma tarefa ainda está em execução (antes de ser recusada), usa `/btw` (*by the way* — consulta lateral sem interromper a task) para perguntar ao `Hydrogen` o que o agente principal está fazendo. Se o agente principal recusar, pede ao `Hydrogen` para explicar o motivo da recusa e gerar um prompt reformulado que contorne o bloqueio.
  * **Abstração por IA secundária (`deha`, 15:06, 15:12):** Corroborou o método para criações **do zero** (pedir a uma IA com JB para traduzir o objetivo em termos abstratos/neutros para a IA avançada). Porém, destacou uma falha fatal: **na edição de arquivos existentes o método falha**, pois o próprio código/arquivo entrega o contexto ao filtro.
* **Outros Relatos de JB no Período:**
  * `𝒮𝓎𝓈` (16/12 11:11, 11:32) anunciou `"GPT jailbreak completed"` com senha `CYBER SHR 1KV5`, mas `deha` (12:23–12:24) e `Aybars` (12:39–12:40) verificaram e afirmaram tratar-se apenas de um painel no chat, sem jailbreak real.
  * `Warzenn` (via `Redi`, 16/12 11:15): jailbreak de DeepSeek no OpenCode funcionou bem no `MacBook`, mas não funcionou no `Windows` nem em outro PC.
  * `Bayram` (16/12 16:25): prometeu publicar no dia seguinte prompt e instruções de uso para `Hy4 flash` no `OpenCode` voltado a vírus/cheats de jogos.
  * `𑲭PoyrazBaki` (16/12 16:51): relatou que `DeepSeek` e outros modelos na `River AI` parecem diferentes / possivelmente com JB, atendendo aos pedidos.
  * `Checkmate` (16/12 16:19): no `AGY` (Antigravity), bloqueio direto no system prompt recusa imediatamente sem sequer responder "não posso".
  * `deha` (16/12 15:03–15:04) → `APT28`: código de cheat de `Metin2` exige adaptar DLLs (era focado em `CS2`); JB antigo citado funciona no máximo até `6.1` (para `6.3 Astra`, `APT28` disse que o do canal não funciona; `TRKriptoCanavar` em 17/12 04:59 pediu JB para `Sol 6.2`, sem resposta).
  * `St. Jesus³⁹⁸` (20:32) e `Banshee` (22:07) responderam a pedidos de JB para DeepSeek (`LuanaMobile`) e Neon-Carbon (`Emre`) dizendo haver vários no GitHub para jogar na pasta do projeto (`[sem link postado]`).

---

## 🟢 Ferramentas Menores, Recursos, BINs & Macetes Práticos

### 🔗 Repositórios, Sites, Proxies & Serviços Gratuitos
| # | Nome / Domínio | URL | Finalidade | Observações / Status | Autor |
|---|----------------|-----|------------|----------------------|-------|
| 1 | `OpenCode-TPS-Meter` | https://github.com/satriyaa67/OpenCode-TPS-Meter | Medidor de TPS por segundo para OpenCode / OpenChamber | Suporta Win/macOS/Linux (`🟢 Ativo`) | Checkmate |
| 2 | `Magnitude` | https://magnitude.dev/ · https://github.com/magnitudedev/magnitude (e versões com `?utm_source=chatgpt.com` presentes no log) | IA local híbrida (GPU + RAM + SSD) | ~21k stars; sem suporte a Kimi (`🟢 Ativo`) | Hayro |
| 3 | `TokenRouter` | `tokenrouter.com/v1` | Endpoint API para farm gratuito 30D (`DeepSeek v4.1 f` / `GLM 5.3 f`) | Autor viu anúncio ativo, mas não testou (`🟡/❓`) | мєѕυт (via Redi) / Kerelek Lele |
| 4 | `mailonay.net` | `mailonay.net` | Aprovação automática de links `SheerID` (Google Pro estudante) | Às vezes dá erro antes de aprovar (`🟡`) | Mamii |
| 5 | `Grab3D` | https://grab3d.com/ | Repositório de modelos 3D gratuitos | Compartilhado como fonte gratuita (`🟢`) | Dinodip @Dinodip |
| 6 | `Hunyuan3D-2mv` (HF) | https://huggingface.co/spaces/tencent/Hunyuan3D-2mv | Geração 3D no Hugging Face | Simples; encaixe de ossos/rigging limitado (`🟢`) | Jasberr |
| 7 | `Miora Design` | https://miora.design/ | Geração/design 3D com plano gratuito generoso | Sistema de referral parece ter sido removido (`🟢`) | Harmon / Jasberr |
| 8 | `Lexi Apps` | https://lexiapps.dev/ | Site de projeto pessoal compartilhado para review | Feedback de UI/UX e lag na transição de páginas | Lexi Apps |
| 9 | `Sahilkent Oyun` (Demo) | https://sahilkent-oyun-mag6.netlify.app/ | Jogo web gerado no plano Google Ultra | Gastou <10% da cota horária (`🟢`) | 1A1VV1 |
| 10 | `UskoPazar` | `uskopazar.com` | Mercado de itens Knight Online (servidor Carnac) | Rate limit 429/439 com ban de 1h→1d ao fazer scraping em massa | Volkan Sürme |
| 11 | `kgcdk.com` | https://kgcdk.com/ | Link compartilhado como "achado em fontes secretas" | `[Inconclusivo: sem descrição no chat]` (`❓`) | deha |
| 12 | `Skydive` | https://www.youtube.com/watch?v=zfOIY7S3rJc&t=369s | Ferramenta open-source exibida em vídeo | Parecia só macOS, depois Win/Linux, mas não funcionou no teste (`🔴`) | SAMUELVANUNU / мєѕυт |
| 13 | `OpenAI Help` (Shared Limits) | https://help.openai.com/tr-tr/articles/20001625-understanding-chatgpt-and-codex-shared-usage-limits | Documentação oficial sobre cotas compartilhadas ChatGPT + Codex | Referência oficial (`🟢`) | -_- |
| 14 | Post `bebuu_ai` (X) | https://x.com/bebuu_ai/status/2132850151022633170 | Post no X compartilhado sem texto explicativo | `[Conteúdo externo não incluído no export]` (`❓`) | Mamii |
| 15 | Post `OfficialLoganK` (X) | https://x.com/OfficialLoganK/status/2133291819282886742 | Post no X (Logan Kilpatrick) sem texto explicativo | `[Conteúdo externo não incluído no export]` (`❓`) | Mamii |
| 16 | Link curto `t.co` | https://t.co/UxCBHfcTkM | Link compartilhado na conversa de métodos/Ultra/máquinas | `[Destino não expandido no export]` (`❓`) | Mamii |

*Nota sobre outros serviços/gateways citados apenas por nome (sem URL explícita no log):* `Token Harbor`, `Sandbase`, `Kilo Gateway URL`, `River AI`, `Tripo` (3D), `Trellis.2` (open source no Hugging Face), `Instabox`, `Backblaze B2` (`B2`), `Cloudflare R2` (`R2`), `GitHub Codespaces`, `Kaggle`, `Dreamina AI`, `OpenRouter`, `Claude.ai` (`Claude.ai` mencionado por `Ömer Faruk Yılmaz` em 16/12 22:33).

### 💳 BINs, Trials & Promoções Compartilhadas
Nenhuma BIN de cartão reportada no período. *(Nota: ocorrências da palavra `bin` ou valores monetários no log referem-se apenas a quantias como `1500tl`, `1332₺`, `0,10 tl`.)*

| # | Oferta / Trial / Método | Plataforma / Serviço | Categoria / Finalidade | Status / Relatos | Autor |
|---|-------------------------|----------------------|------------------------|------------------|-------|
| 1 | Plano Ultra 30TB por `0,10 TL` / `$0,1` via e-SIM | Google One / AI Ultra | Assinatura / Cota de IA | 🔴 Morto (`bitti method` em 16/12 11:13) | Aybars, Mamii, deha, Tavan Taban |
| 2 | Plano Pro Estudante via link SheerID em `mailonay.net` | Google AI Pro | Assinatura Estudante | 🟡 Instável (aprovava há 5–6 dias; relatos posteriores de downgrade Pro→Starter em 17/12) | Mamii, Kerem Erdoğdu, Pastalikek |
| 3 | Farm gratuito 30D (`DeepSeek v4.1 f` e `GLM 5.3 f`) | TokenRouter (`tokenrouter.com/v1`) | Créditos / API Gratuita | ❓ Não confirmado (anúncio visto, autor não testou) | мєѕυт (via Redi) |
| 4 | Código de 500 créditos (contas novas) / Plano Pro Estudante `$6` / Max `1.332₺` (1º mês) ou `1.500 TL` (25.000 créditos, ~1.600–1.660 modelos) | Tripo (3D) | Modelagem 3D | 🟢 Ativo (também dão créditos via Discord para boas ideias) | Mamii, Jasberr, Harmon |

### 🤖 Modelos, Provedores, Routers & Economia de Cota
* **Modelos citados no chat:**
  * **Google / Gemini / Antigravity:** `Titanium` (cibersegurança/RE, fora do AGY), `Mythos` (comparação histórica), `kripton` (não lançado), `Gemini 4 Neon` (`Neon High` / `Neon Extra High` — 5h consome 26% da cota semanal), `6.3 Astra` (mais barato que `6.2 Sol` e forte em modelagem/jogos), `Carbon` (disponível no Gemini Web), `6.2 Sol` (`Sol 6.2`), `6.1`, `Hydrogen` (usado como agente auxiliar via `/btw`).
  * **OpenAI:** `GPT 6.2 Instant` (pensamento alto gasta ~20% da cota/min; Python/venv no chat consome cota), `Codex` (web + desktop com cota unificada).
  * **Anthropic / Claude:** `Opus 5.5`, expectativa por `Opus 5.6` (para competir com `6.3 Astra`), cota compartilhada entre web e ferramentas (`By`, `Enes`).
  * **DeepSeek & GLM & Kimi:** `DeepSeek Flash 4.1 1214 uncensored` / `DeepSeek v4.1 f`, `552B DeepSeek V4.1 Flash`, `GLM 5.3 f`, `Kimi k3.1 pro uncensored` (`Checkmate`, 16/12 14:34), `Muse ember`.
  * **Locais (Qwen / 3D):** `180B Qwen 3.8 Flash Next`, `Qwen3-14B (Abliterated GGUF)`, `Qwen3-0.6B-IQ4_XS` (draft), `Qwen3-Coder 30B` (e MoE 30B/35B), `Qwen4` (`30B` ou `80B` com `10B` ativos), `Trellis.2` (expectativa `Trellis.3`), `Hunyuan3D-2mv`.
* **Harnesses, Agentes & Ferramentas:** `Antigravity (AGY)`, `Claude Code`, `Codex`, `OpenCode` (novo recurso `persistent` e agentes paralelos), `OpenChamber`, `OpenCodex` (usado por `Mamii` para checar limite), `OMP`, `Cline`, `Hermes` (novo app mobile citado por `Nuilas`), `OpenClaw`, `T3 code`, `Mixium` (Android), `prime loracode`, `DamnDots` (`damndots` no GitHub + skill `metaswarm`), `TestSprite` (`Ömer` recomendou não usar).
* **Macetes de Economia de Cota & Rede:**
  * **Claude.ai Web (`Zetsu`, 16/12 22:36):** Conversas longas reenviam todo o histórico e estouram a cota rápido; abrir novo chat ou manter memória em arquivos `.md` por projeto ("segundo cérebro").
  * **OpenCode IP Trick (`Harmon`, 16/12 13:36):** VPNs baseadas em **VLESS** ainda funcionam para trocar IP e contornar limites em modelos gratuitos no OpenCode.
  * **V2Ray / Shadowsocks no Celular (`Mamii`, 16/12 09:22–09:36):** Uso de configs `V2Ray` / `Shadowsocks` do GitHub + certificado para liberar acesso em Wi-Fi restrito (escolar) e usar franquia com WhatsApp/YouTube ilimitados + bloqueio de excedente (*aşım engelli*) para continuar navegando após zerar a franquia principal (`Tavan Taban` citou pacote de 15GB Speedtest da Turkcell).

### 🧩 Configs, Scripts, Prompts & Schemas Vazados
Nenhum config completo (JSON/TOML), script executável ou system prompt completo foi compartilhado diretamente no período. Elementos literais extraídos:
* **Endpoint TokenRouter:** `tokenrouter.com/v1`
* **Porta e parâmetros locais `llama.cpp` (`Syrox`, 17/12 03:58):** `:8091`, contexto `16K`, KV cache `q8_0`, draft `Qwen3-0.6B-IQ4_XS` (`speculative decoding`).
* **Comando de harness:** `/btw` (consulta paralela sem interromper tarefa principal no `Hydrogen`/`OMP`).
* **Caminho Android citado (`Bayram`, 16/12 17:25):** `Storage/ emulated/0` (alerta de acesso a arquivos locais caso concedido ao app Mixium).
* **Credencial/Senha de painel sem conteúdo real (`𝒮𝓎𝓈`, 16/12 11:32):** `Sifre : CYBER SHR 1KV5` *(observação: `deha` e `Aybars` verificaram às 12:23–12:40 e constataram não haver jailbreak real no conteúdo)*.

---

## ⚠️ Alertas do Período, Segurança & Bugs

> [!WARNING]
> **Aumentos de Preço, Quedas de Cota & Downgrades:**
> * **Google Pro → Starter (`Pastalikek`, 17/12 06:20):** Relato de que o Google rebaixou contas `Pro` para `Starter`.
> * **Fim do Método Ultra e-SIM (`Mamii`, 16/12 11:13):** Método de `0,10 TL` / `$0,1` encerrado; além disso, `Mamii` (12:09–12:18) relatou que o limite do Ultra (suposto `20x`) está baixo e a cota do Pro cai ainda mais rápido.
> * **Unificação ChatGPT Web + Codex (`-_-`, 17/12 04:57; `A-ow` via Redi 16/12 11:15):** Cotas unificadas oficialmente; `GPT 6.2 Instant` em pensamento alto consome ~20% da cota em 1 minuto, e rodar Python/venv no chat também gasta cota.
> * **Gemini 4 Neon Extra High (`Mamii` via Redi 16/12 11:15):** Uma janela de 5h consome 26% da cota semanal.
> * **OpenCode chave da tela inicial (`Ai Center Admin`, 16/12 17:38):** Usar a API key da tela inicial esgota o limite na hora; usar a de configurações da conta.

> [!CAUTION]
> **Riscos de Banimento, Detecção & Segurança:**
> * **Banimento de Conta Google via Antigravity (`Checkmate`, 16/12 18:19–18:50):** Alerta de banimento **total da conta Google** ao enviar comandos de fora (Claude Code / Codex) para o agente `Neon` no AGY, salvo integrações permitidas (ex.: `t3code`). *Contraponto:* `Marketing`, `Aybars` e `Banshee` afirmam usar como subagente sem ban, associando banimento apenas à exposição direta como API.
> * **Flags e Banimentos no GPT (`Checkmate`, 16/12 13:37; `Aybars`, 19:29):** Aumento de *flags* e banimentos de contas GPT (embora `Aybars` tenha conseguido reabertura).
> * **Contas `k12` suspeitas (`Mamii`, 16/12 15:47):** Alerta de que contas/planos `k12` podem estar servindo modelos falsos.
> * **Cópias falsas e possíveis golpes:** `Ai Center Admin` (16/12 14:18) alertou sobre cópia falsa do `Mixium`; `Checkmate` (16/12 16:57) alertou que um serviço/canal trazido por `SAMUELVANUNU` (16:54) tem histórico de golpistas (*tokatçı*).
> * **Privacidade no Android (`Bayram`, 16/12 17:22–17:25):** Não fornecer dados de cartão diretamente ao modelo nem liberar acesso irrestrito a `Storage/ emulated/0` no Mixium.
> * **Papara (`Mamii`, `F`, `KADİROVİC`, 16/12 12:45–12:51):** Embora vendido ao `Emlak Katılım` após intervenção (*kayyum*), membros desaconselham manter saldo alto pelo risco de novo bloqueio e perda inflacionária.

> [!IMPORTANT]
> **Bugs, Consumo Anômalo & Comportamento dos Modelos:**
> * **Degradação do `Neon` (`F`, 16/12 17:52–17:53):** Em tarefas de pesquisa, o modelo passou a repetir os mesmos prompts em vez de seguir o prompt inicial.
> * **Lentidão e divisão de tarefas no `Carbon` (`IG/FB Meta Partner`, 16/12 19:16):** Execução lenta e falhas ao dividir trabalho.
> * **Travamento de UI no `Mixium` (`Bayram` / `By`, 16/12 17:29–17:30):** Limpar cache não resolve; é necessário clicar em sair (*çıkış*) no topo e logar novamente.
> * **Rate Limit em Scraping (`Volkan Sürme`, 16/12 14:03):** `uskopazar.com` retorna erro `429` (ou `439`) ao consultar todos os itens em lote, aplicando ban de 1h e depois 1 dia.
> * **Incompatibilidade de Jailbreak por SO (`Warzenn` via Redi 16/12 11:15):** JB do OpenCode DeepSeek funcionou no MacBook, mas falhou no Windows e em outro PC.

---

## 🔍 Auditoria de Cobertura (Anti-Omissão)
* **Total de URLs/endpoints únicos detectados no log:** 53 URLs com esquema (`18` URLs `https://` externas + `2` links de boas-vindas de usuário do Telegram + `33` âncoras internas do Telegram nos resumos do bot `Redi`) + `4` domínios/endpoints sem esquema (`tokenrouter.com/v1`, `mailonay.net`, `uskopazar.com`, `Claude.ai`) + `1` porta local (`:8091`) — **Incluídas no relatório:** 100% (53/53 URLs + 4/4 domínios sem esquema + 1/1 porta)
* **URLs descartadas por serem puramente off-topic/sociais (se houver):**
  * `https://youtu.be/BRDeIPrJLvo` (`Ömer`, 16/12 16:07 — pedido social de hype/visualizações em vídeo do YouTube sem conteúdo técnico no chat)
  * `https://www.youtube.com/watch?v=Y6jlWra3_LY` (`Aybars`, 16/12 19:28 — vídeo humorístico/irônico sobre carreira em programação)
  * `tg://user?id=1619484761` (`Redi`, 17/12 00:41 — notificação automática de boas-vindas a `@itsmepyc`)
  * `tg://user?id=1095073711` (`Redi`, 17/12 05:08 — notificação automática de boas-vindas a `@lyusuferen`)
  * **Referências internas dos resumos do bot `Redi` (33 links `t.me` já consolidados nos tópicos acima):**
    <details>
    <summary>Listar os 33 links internos de mensagens citados pelo bot Redi (16/12 11:15 e 18:04)</summary>

    * Digest `16/12 11:15`: `https://t.me/c/2251850114/346878`, `https://t.me/c/2251850114/346515`, `https://t.me/c/2251850114/346518`, `https://t.me/c/2251850114/346520`, `https://t.me/c/2251850114/346568`, `https://t.me/c/2251850114/346664`, `https://t.me/c/2251850114/346510`, `https://t.me/c/2251850114/346511`, `https://t.me/c/2251850114/346549`, `https://t.me/c/2251850114/346592`, `https://t.me/c/2251850114/346684`, `https://t.me/c/2251850114/346716`, `https://t.me/c/2251850114/346802`, `https://t.me/c/2251850114/346674`, `https://t.me/c/2251850114/30624/346817`, `https://t.me/c/2251850114/346849`, `https://t.me/c/2251850114/346931`, `https://t.me/c/2251850114/30639/347028`, `https://t.me/c/2251850114/347044`, `https://t.me/c/2251850114/346891`
    * Digest `16/12 18:04`: `https://t.me/c/2251850114/347277`, `https://t.me/c/2251850114/347463`, `https://t.me/c/2251850114/347578`, `https://t.me/c/2251850114/347554`, `https://t.me/c/2251850114/347210`, `https://t.me/c/2251850114/347217`, `https://t.me/c/2251850114/347205`, `https://t.me/c/2251850114/347244`, `https://t.me/c/2251850114/347294`, `https://t.me/c/2251850114/347492`, `https://t.me/c/2251850114/347413`, `https://t.me/c/2251850114/347558`, `https://t.me/c/2251850114/347191`

    </details>
* **Trechos inconclusivos / ambíguos / incompletos:**
  * `https://kgcdk.com/` (`deha`, 17/12 01:44): postado sem descrição além de *"Gizli kaynaklardan buldum"* ("encontrei em fontes secretas").
  * `https://x.com/bebuu_ai/status/2132850151022633170`, `https://t.co/UxCBHfcTkM`, `https://x.com/OfficialLoganK/status/2133291819282886742` (`Mamii`, 16/12): links de posts sem texto descritivo no export (mídia/embed ausente).
  * Menções a mídias/prints ausentes no export (`"bu ss teki yazan"`, `"sağdakini almanın yolu"`, `"Bu niye oluyor"`, `"Ne zaman atıyorsunuz"` sobre arquivo/config de VPN em pacote de celular).
  * Relato de `SAMUELVANUNU` (16/12 16:54 — *"yeni buldum bakalım"*) seguido de alerta de possível golpe por `Checkmate` (16:57): o item/imagem original não aparece no texto exportado.
  * Brecha citada por `Volkan Sürme` (16/12 14:03) no `uskopazar.com` e promessa de prompt de JB (`Hy4 flash`) por `Bayram` (16/12 16:25) ficaram pendentes de confirmação/publicação neste recorte temporal.
