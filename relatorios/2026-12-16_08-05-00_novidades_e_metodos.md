# ⚡ Panorama de Novidades, Métodos & IA

> **Arquivo Analisado:** `historico.md` | **Cobertura:** 2026-12-14 09:28:33 a 2026-12-16 08:01:17 | **Linhas/Msgs:** 1.754 linhas / 1.748 mensagens | **Idioma Original:** Turco (`tr`) → PT-BR

### 📋 Resumo Executivo & Destaques
* **Google AI Ultra 20x (30TB) via Google Fi (~$0,10 / ~5 TL) + eSIM (`🔴 Morto / Patchado`):** O método de maior repercussão do período permitiu ativar Google AI Ultra (20x, Gemini 4 Carbon, Flow, Colab e 6 meses de YouTube Premium) pagando apenas ~$0,10 via plano de 6 linhas do Google Fi + upgrade no Google One. Funcionou amplamente em 15/12 (sobretudo em iPhones e alguns Samsung/Pixel; bloqueado em Xiaomi/Honor/Poco), mas foi dado como **patchado/fechado** na madrugada/manhã de 16/12 (`Emre`, `Kerem Erdoğdu`, `Checkmate`).
* **Antigravity + Gemini MCP Bridge via Magpie (`🟢 Ativo / Confirmado`):** Guia completo publicado por `Ömer` (15/12 22:18) integrando a sessão autenticada do Gemini Web diretamente ao Antigravity via plugin `Gemini MCP Bridge` no app **Magpie** — combinando os dois pools de cota (até ~3x capacidade) sem API Key, Reverse Proxy ou ACP.
* **OpenAI Skydive & Clone Open-Source `freefall` + Fusão de Cotas OpenAI (`🟢 Ativo / ⚠️ Alerta`):** O novo recurso **Skydive** (computer use ultrarrápido da OpenAI, restrito ao macOS e planos ChatGPT Pro/Business) dominou o chat; em 16/12 08:01 foi compartilhada a alternativa open-source [`walidboulanouar/freefall`](https://github.com/walidboulanouar/freefall). Em paralelo, a OpenAI **unificou as cotas Web e Codex** (`A-ow`, `Ramoo` 15/12), causando consumo acelerado (20% da cota de 5h em 1m32s no `GPT 6.2 Sol`).
* **DeepSeek 1214 / V4.1 / V4.2 Flash — APIs Gratuitas & Jailbreaks (`🟢 Ativo / Confirmado`):** Lançamento do DeepSeek 1214, API gratuita compartilhada em `https://api.tokenrouter.com/v1` (DeepSeek v4.1 f e GLM 5.3 f), DeepSeek 4.2 Flash gratuito a 300 tokens/s no Sandbase, além dos métodos de jailbreak via plugin **`dsh-purge`** e arquivo `agent.md` (`deepseekv4-1-flash-1214.md`).
* **Gemini for Business (5x Pro / 1 Mês Grátis) & Suporte ao Antigravity (`🟡 Instável / Parcial`):** Método com 5 vagas gratuitas mediante domínio próprio (workaround com Resend + Cloudflare); suporte ao Antigravity saiu do estado `(soon)` em 15/12, embora com relatos mistos de acesso e verificação de identidade.
* **Alerta Crítico de Malware (`🚨 RSCode`) & Desgaste de SSD (`⚠️ Corrigido`):** `Mamii` (15/12 16:04) alertou que o **RSCode** (*Visual Studio Code em Rust*) contém **vírus** (solicitou acesso ao firewall para a Calculadora do Windows). Já o bug de escrita excessiva em SSD (2–3 GB contínuos) no Antigravity foi reportado como **corrigido** por `Zetsu` (15/12 16:52).

### 🗂️ Índice Rápido de Itens Extraídos
| # | Data/Hora | Item / Ferramenta / Método | Categoria | Status | Autor(es) |
|---|-----------|----------------------------|-----------|--------|-----------|
| 1 | 15/12 07:14 – 16/12 07:57 | Google AI Ultra 20x (30TB) via Google Fi ($0,10) + eSIM | Método / Trial | 🔴 Morto / Patchado | bilinmeyenkomut, Tavan Taban, Mamii, Lexi Apps, Emre, 𝐀𝐊𝐑𝐄𝐏, Haybinalim, Zetsu, Aybars, rA, Checkmate |
| 2 | 15/12 22:18 | Antigravity + Gemini MCP Bridge (via Magpie) — 3x Cota | Ferramenta / MCP | 🟢 Ativo / Confirmado | Ömer |
| 3 | 14/12 16:13 – 15/12 21:56 | Gemini for Business (1 Mês Grátis, 5 Seats) + Antigravity | Método / Trial | 🟡 Instável / Parcial | Ysss (via Redi), Arda, Mamii, Volkan Sürme, Aybars, Eta |
| 4 | 14/12 09:31 – 16/12 03:35 | Métodos Vigentes Google AI Pro/Plus, SheerID & Desban Antigravity | Método / Workaround | 🟢 Ativo / Confirmado | Mamii, Zetsu, Tavan Taban, Okan, Ça Y, Bayram |
| 5 | 15/12 09:24 – 16/12 08:01 | OpenAI Skydive (Computer Use) & Alternativa Open-Source `freefall` | Novidade / Repo | 🟢 Ativo / Confirmado | ereny03, Mamii, SAMUELVANUNU, The Samuel, Lexi Apps, yeb |
| 6 | 14/12 09:28 – 16/12 07:24 | DeepSeek 1214 / V4.1 / V4.2 Flash, TokenRouter API & Jailbreaks | Modelos / API / JB | 🟢 Ativo / Confirmado | Mamii, KadimKrallik, Pantear, Lexi Apps, Warzenn, мєѕυт |
| 7 | 14/12 11:10 – 16/12 04:06 | GPT 6.3 Astra, GPT 6.2 Sol, K12 (`huiyu-pay`), Promo ChatGPT & Cotas | Modelos / Loja / Alerta | 🟡 Instável / Parcial | ENES, Tavan Taban, F, 𝐋𝐚𝐩𝐥𝐚𝐜𝐞, deha, Bex, мєѕυт, Zetsu, A-ow, Ramoo |
| 8 | 14/12 11:46 – 16/12 07:34 | Gemini Agent, Teste de Rota Claude & Referrals/Descontos Claude Pro | Novidade / Promo | 🟢 Ativo / Confirmado | Mamii, Melih, Claude Ref Avcısı, Bex, ENES, Efe |
| 9 | 14/12 09:38 – 15/12 12:46 | IA Local (Qwen4 35B em 6 GB VRAM), Kimodo, Winter Mail & Adaletli Baba | Local AI / Open-Source | 🟢 Ativo / Confirmado | Aydın, Tavan Taban, deha, Nuilas, VoidWalker / Mayk #IHBARCI, yeb |
| 10 | 14/12 10:18 – 16/12 02:35 | Gateways $0 (`models.dev`), FreeAI, Alibaba Cloud $6, VPNs & Utilitários | Recursos / Proxies | 🟡 Instável / Parcial | Bekir Arslan, Kerelek Lele, deha, Haybinalim, Aybars, Mamii, Zetsu, Ömer |
| 11 | 15/12 16:04 | Alerta de Malware: RSCode (VS Code em Rust) infectado | Segurança | 🔴 Crítico / Evitar | Mamii (confirmado via Redi) |

---

## 🔴 Novidades Mais Importantes & Métodos Principais

### 1. [15/12–16/12] Google AI Ultra 20x (30TB) via Google Fi (~$0,10 / ~5 TL) + eSIM
> **Autor(es):** `bilinmeyenkomut` (15/12 07:14), `Tavan Taban` (15/12 07:24, 15:09–15:16; 16/12 04:57–05:01), `Mamii` (15/12 10:31–19:51), `Lexi Apps` (15/12 10:39–12:08), `Emre` (15/12 11:04–16:59; 16/12 05:38), `𝐀𝐊𝐑𝐄𝐏` (15/12 11:59–12:02), `rA` (15/12 12:49–19:08), `Haybinalim` (15/12 14:14–14:45), `Zetsu` (15/12 14:20–19:19), `H A` (15/12 14:14–15:49), `1A1VV1` (15/12 15:52–16:22), `F` (15/12 16:26–17:53), `Aybars` (15/12 16:50–19:57; 16/12 07:57), `Hüseyin D.` (15/12 16:50–18:13), `NodesRun` (15/12 17:13–17:49), `Melih` (15/12 17:20–17:37), `St. Jesus³⁹⁸` (15/12 17:24–17:45), `Sait Jerome` (15/12 18:10–19:19), `Kerem Erdoğdu` (16/12 04:54–05:39), `Checkmate` (16/12 07:45) | **Link/Repo:** https://fi.google.com/about/plans/unlimited-premium?srsltid=AY6E960scDdAouqFxVqs4DWXkvkBDGPj4Da6-jzFHTEOAPgr2_UqsEGa&numpeople=6 | **Status:** 🔴 Morto / Patchado / Cancelado | **Endpoint/Plataforma:** Google Fi / Google One (`one.google.com`)

* **Contexto & Funcionamento:**
  Método originado em posts chineses no X (que também impulsionou a volta de vendas de contas Ultra no fórum R10, segundo `bilinmeyenkomut` 15/12 07:14). Consistia em assinar o plano **Google Fi Unlimited Premium** configurando 6 vagas (`numpeople=6`), pagar apenas a cobrança de verificação (~$0,10 / ~5 TL), ativar o eSIM via aplicativo Google Fi com VPN dos EUA para liberar o benefício de 100GB do Google One, e em seguida fazer upgrade no `one.google.com` para **Google AI Ultra 20x (30TB)** — cuja cobrança (+$187 a +$198) só era agendada para o ciclo do mês seguinte.
  * **Fontes originais citadas no chat:**
    * https://x.com/zhuxufng154415/status/2132780828820222137?a=COASNSBLpD3nJqvHdfU&s=46 (`Tavan Taban`, 15/12 07:24)
    * https://x.com/zhuxufng154415/status/2132829743871610961 (`Mamii`, 15/12 10:31)
    * https://x.com/jackluos3lpo/status/2132793045330599956 (`Lexi Apps`, 15/12 10:42; `Zetsu`, 15/12 16:28)
    * https://x.com/0x1900/status/2132801254313369909?a=B6r_dln1qs-JPqSNhdQ&s=20 (`𝐀𝐊𝐑𝐄𝐏`, 15/12 11:59) e https://x.com/0x1900/status/2132801254313369909?s=20 (`Mamii`, 15/12 12:43, 12:47, 13:03)
    * https://x.com/jonnyhlkw/status/2132671999789117916?a=aUqhAR2JxIITd1ncKo0&s=46 (`rA`, 15/12 13:44)
    * Link encurtado direto do fluxo: https://t.co/x6zfX4kE9h (`Mamii`, 15/12 17:20, 18:07)
    * Grupo aberto pelo autor chinês: https://t.co/kkmso0EsH0 e https://x.com/zhuxufng154415/status/2132997948795658663 (`Mamii`, 15/12 21:48)
    * Discussão interna no grupo sobre risco de banimento: https://t.me/kodu_group/30649/345576 (`iseecarus`, 15/12 20:49)

* **Passo a Passo / Instalação / Configuração:**
  <details>
  <summary>Passo a Passo Completo (Tradução da guia postada por Aybars [15/12 18:08] + notas práticas do chat)</summary>

  1. **Pré-requisitos:**
     * Conta Google pessoal limpa (`temiz hesap`, sem assinatura ativa; contas da Turquia funcionaram segundo `Emre` e `Mamii`).
     * Endereço de cobrança válido dos EUA — gerador citado: https://address.333186.xyz/zh-CN/?country=us (`Aybars`, 15/12 18:08) ou exemplo gerado via Gemini por `Zetsu` (15/12 16:50): `1900 SW 4th Ave, Suite 5000, Portland, OR 97201`.
     * Cartão virtual com pequeno saldo (~10 TL; Garanti e Enpara funcionaram; Papara foi recusado para `Mamii`).
     * Celular desbloqueado compatível com **eSIM** + **VPN dos EUA** (ativada antes do pagamento até o fim do processo; citadas: Proton VPN 9 TL/mês, Pop VPN 6 meses grátis com `FREE6M`, Passepartout VPN no iOS: https://apps.apple.com/tr/app/passepartout-vpn-client/id1433648537?l=tr).
  2. **Cadastro no Google Fi (Web — PC ou celular):**
     * Abrir https://fi.google.com/about/plans/unlimited-premium?srsltid=AY6E960scDdAouqFxVqs4DWXkvkBDGPj4Da6-jzFHTEOAPgr2_UqsEGa&numpeople=6 (ou https://t.co/x6zfX4kE9h).
     * Selecionar **6 pessoas/vagas** no plano **Unlimited Premium** (sem código promocional).
     * Para todas as **6 vagas**, selecionar *"Bring your own phone"* (ou o primeiro Pixel no canto superior esquerdo, conforme `Emre` e `Mamii`) e escolher **eSIM**.
     * Inserir endereço dos EUA e cartão virtual → confirmar pagamento de verificação (~$0,10 / ~5 TL).
  3. **Ativação do eSIM (Celular com Wi-Fi + VPN EUA):**
     * Instalar e abrir o app **Google Fi** na mesma conta Google.
     * Selecionar `New number` e seguir o fluxo para baixar/instalar o perfil eSIM (no iPhone adicionar número celular; no Android ativar direto no app). Se travar, reiniciar o aparelho (`Tavan Taban`).
     * Confirmar que o benefício **Google One 100GB** apareceu na conta.
  4. **Upgrade para Google AI Ultra 20x (30TB):**
     * Acessar `one.google.com` → Gerenciar assinatura → Alterar/Fazer upgrade para **Google AI Ultra 20x (30TB)** (exibe +$187 ou +$198 para cobrança futura).
     * Confirmar usando cartão virtual (e zerar/cancelar o cartão virtual logo depois para evitar cobrança no mês seguinte, conforme `rA` 15/12 19:07 e `Tavan Taban` 16/12 05:01).
  5. **Cancelamento / Proteção contra cobrança:**
     * Fazer downgrade antes da renovação ou excluir o perfil de pagamento em https://payments.google.com/gp/w/u/6/home/settings (`F`, 15/12 17:49). Para quem não conseguiu ativar o eSIM, o suporte do Fi afirmou que não há cobrança até a ativação (`Zetsu`, 15/12 16:02, 17:48).

  </details>

* **Parâmetros, Modelos, Limites & Requisitos:**
  * **Benefícios liberados:** **Google AI Ultra 20x (30TB)**, acesso a **Gemini 4 Carbon**, **Gemini 4 Neon**, **Gemini 4 Hydrogen**, **Flow**, **Colab**, **6 meses de YouTube Premium** (`Emre` 15/12 11:09, 15:38) e compartilhamento via **Grupo Familiar** (exige que ambas as contas estejam no mesmo país/região; há limite de convites enviados segundo `Mamii` 15/12 18:28, 19:50).
  * **Consumo no Ultra:** `Emre` (15/12 15:37) relatou que um projeto pequeno no Carbon gastou 7% da cota de 5h e 0% da semanal; já `Lexi Apps` (15/12 12:05–12:08) teve consumo pesado ao disparar ~15–30 agentes simultâneos de `Carbon` via swarm no Antigravity.

* **Observações, Workarounds & Contrapontos do Chat:**
  * **Compatibilidade por marca/hardware:** Funcionou bem em **iPhone** (ex.: iPhone 11, 18/19 Pro Max — `Emre`, `Aybars`, `1A1VV1`, `H A`, `St. Jesus³⁹⁸`, `rA`) e em alguns **Android/Samsung/Pixel** (`Haybinalim` 15/12 15:18). **Falhou consistentemente em Xiaomi, Poco e Honor** (`Zetsu`, `NodesRun`, `Hüseyin D.`, `F` — o eSIM instala mas não ativa; tratados como lista restrita pelo Google Fi).
  * **Limite por aparelho:** `Emre` (15/12 15:18, 16:41, 17:49) conseguiu **2 contas por iPhone**; a 3ª falhou (provável fingerprint do dispositivo; suporte pediu nota fiscal do aparelho). Emuladores (ex.: MuMu) não ativam eSIM (`W3bayzes`, `Mamii` 15/12 16:53). Aluguel de celular/eSIM em sites chineses custava $10–$30 (`F`, `Mamii`, `Balkan`), considerado inviável.
  * **Encerramento do método (16/12):** Às 05:01 `Kerem Erdoğdu` já recebia erro *"something went wrong"* ao tentar o upgrade no Google One; às 05:38 `Emre` reportou *"fixlendi diyolar"* (dizem que foi patchado); às 07:45 `Checkmate` confirmou *"patlatmışlar"* (derrubaram/fecharam o método).

---

### 2. [15/12] Google Antigravity + Gemini MCP Bridge (via Magpie) — Até 3x Capacidade de Cota
> **Autor(es):** `Ömer` (15/12 22:18) | **Link/Repo:** https://usemagpie.ai/ · https://github.com/DaBinBinah/gemini-mcp-bridge · https://gemini.google.com/app | **Status:** 🟢 Ativo / Confirmado | **Endpoint/Plataforma:** Google Antigravity + Gemini Web + Magpie

* **Contexto & Funcionamento:**
  Google Antigravity e Gemini Web possuem pools de cota independentes. O plugin **Gemini MCP Bridge** (desenvolvido por `DaBinBinah` e instalado dentro do app **Magpie**) conecta a sessão autenticada do Gemini Web diretamente ao menu de modelos do Antigravity. Dessa forma, uma única conta Google passa a utilizar simultaneamente a cota nativa do Antigravity e a cota do Gemini Web, gerando potencial de até **3x mais capacidade de uso** (variável conforme plano e política atual do Google).
  Não utiliza API Key clássica, nem Reverse Proxy, nem ACP.

* **Passo a Passo / Instalação / Configuração:**
  <details>
  <summary>Etapas de Instalação e Configuração (Magpie + Gemini MCP Bridge + Antigravity)</summary>

  1. **Instalar o Magpie e o plugin:**
     * Baixe e instale o **Magpie** em https://usemagpie.ai/.
     * Acesse `Plugins` → aba `Discover` → pesquise por `Gemini MCP Bridge`.
     * Localize o plugin publicado por **DaBinBinah** (repo: https://github.com/DaBinBinah/gemini-mcp-bridge) e clique em `Install`.
  2. **Autenticar no Gemini Web:**
     * No menu lateral do Magpie, abra `Gemini MCP Bridge` e ative o plugin.
     * Clique em `Open Gemini` (https://gemini.google.com/app) e faça login com sua conta Google.
     * Confirme que o status exibe exatamente `Gemini Web - Logged In`.
  3. **Habilitar integração no Antigravity:**
     * No Magpie, vá em `Agent` → localize **Antigravity** (**IMPORTANTE:** selecionar `Antigravity` diretamente, **não** `Antigravity CLI`).
     * Ative a integração, abra a lista de modelos, localize o provedor `Gemini MCP Bridge`, marque os modelos desejados e salve.
  4. **Reiniciar o Antigravity:**
     * Feche completamente o Antigravity e abra novamente.
     * Inicie um novo chat e selecione os modelos adicionados via `Gemini MCP Bridge` no seletor de modelos.

  </details>

* **Parâmetros, Modelos, Limites & Requisitos:**
  * **Modelos disponíveis na bridge:** `Gemini 4 Hydrogen`, `Gemini 4 Neon`, `Gemini 4 Carbon`, `Gemini 3.6 Flash`, `Gemini 3.5 Flash Lite`, `Gemini Web Auto`.
  * **Recomendação inicial do autor:** Ativar `Hydrogen`, `Neon` e `Carbon`.
  * **Requisitos:** Sessão ativa e válida no Gemini Web.

* **Observações, Workarounds & Contrapontos do Chat:**
  * Plugin de terceiros (não é produto oficial do Google); sujeito às políticas de conta e cota do Google.

---

### 3. [14/12–15/12] Gemini for Business (1 Mês Grátis, 5 Seats / 5x Pro) & Suporte ao Antigravity
> **Autor(es):** `Ysss` (via resumo `Redi` 15/12 10:06), `Arda` (14/12 16:13–16:17; 15/12 20:43–21:13), `Mamii` (15/12 20:46–21:56), `Volkan Sürme` (15/12 20:50, 21:15), `Aybars` (15/12 20:52–20:53), `Eta` (15/12 21:14–21:30) | **Link/Repo:** https://gemini.google/business/ · https://one.google.com/about/explore/for-business- `[incompleto no chat]` | **Status:** 🟡 Instável / Parcial / Exige Workaround | **Endpoint/Plataforma:** Google Gemini for Business / Antigravity

* **Contexto & Funcionamento:**
  Trial gratuito de 1 mês do **Gemini for Business** oferecendo **5 licenças (5x Pro)** para quem possui um domínio próprio de e-mail. Na web, chegou a liberar acesso até ao **Gemini 4 Carbon** (`Arda`, 15/12 20:52).
  * **Evolução do suporte ao Antigravity:** Em 14/12 16:13, `Arda` relatou que o Gemini Business **não funcionava no Antigravity** (aparecia como `(soon)`). Em 15/12 20:43, o próprio `Arda` anunciou que o suporte ao Antigravity chegou, porém às 20:52 relatou ainda encontrar erro ao entrar no Antigravity. Às 21:55, `Mamii` conseguiu entrar no Antigravity com a conta Business, mas ao clicar em *Upgrade* (15 dias) selecionou cartão bancário em vez de cartão virtual e o Google disparou verificação de identidade (KYC).

* **Passo a Passo / Instalação / Configuração:**
  <details>
  <summary>Fluxo de Ativação e Criação de E-mail em Domínio Próprio</summary>

  1. Ter um domínio próprio (e-mails temporários como temp mail são rejeitados segundo `Volkan Sürme` e `Mamii`; `Eta` cogitou testar `tempmail.edu.pl` em 15/12 21:30, sem confirmação de sucesso).
  2. **Workaround de e-mail (`Arda`, 15/12 20:58):** Conectar seu domínio ao **Resend** via **Cloudflare** para receber/criar e-mails corporativos personalizados.
  3. Acessar https://gemini.google/business/, rolar até a seção "Equipes e Organizações" (*ekipler ve kuruluşlar*) → clicar em **Experimentar ($0)** usando o e-mail do domínio.
  4. Após ativar o trial no painel administrativo, usar a opção **Assign** para atribuir as **5 seats** a novos endereços de e-mail criados no mesmo domínio (`Mamii`, `Arda` 15/12 21:07–21:13).

  </details>

* **Observações, Workarounds & Contrapontos do Chat:**
  * Caso apareça erro ao registrar o domínio, `Mamii` (15/12 21:25–21:29) sugeriu tentar em aba anônima ou trocar conta/conexão de internet.
  * Usar sempre **cartão virtual** no checkout/upgrade para evitar bloqueio com exigência de documento (`Mamii`, 15/12 21:56).

---

### 4. [14/12–16/12] Métodos Vigentes Google AI Pro / Plus, Aprovação SheerID & Desbanimento Antigravity
> **Autor(es):** `Mamii` (14/12 09:31–09:32, 17:04; 15/12 12:45–12:46), `Zetsu` (14/12 16:01, 16:05), `Tavan Taban` (14/12 18:30–18:31), `Okan` (16/12 00:46, 03:16, 03:28–03:29), `Ça Y` (16/12 03:28, 03:35), `Bayram` (15/12 14:35–15:32, 16:16) | **Link/Repo:** https://t.me/kodu_group/30649/265385 · https://t.me/kodu_group/30649/343465 · https://t.me/kodu_group/30649/341074 · https://t.me/kodu_group/30624/340073 · `mailonay.net` | **Status:** 🟢 Ativo / Confirmado | **Endpoint/Plataforma:** Google AI Pro / Plus / Antigravity

* **Contexto & Funcionamento:**
  Compilado oficial de métodos fixados no grupo (`Zetsu`, 14/12 16:05) + procedimentos práticos de aprovação estudantil (SheerID) e recuperação de contas suspensas no Antigravity:
  1. **Google AI Pro Estudante (até 4 anos, 179₺–205₺/mês — Gemini 4 Neon, Argon, Hydrogen):**
     * **Via serviço pago:** Aprovação SheerID por **$0,50** em `mailonay.net` (`Zetsu` 14/12 16:05; `Mamii` 15/12 12:45–12:46).
     * **Via gerador HTML gratuito (`Tavan Taban`, 14/12 18:30–18:31):** Preencher o formulário SheerID com os dados gerados pelo gerador HTML postado no tópico de métodos → se redirecionar ao portal da universidade, voltar à página anterior → clicar na opção de envio de documento (*"sorun yaşıyorsan belge yükle"*) e anexar o documento gerado com os **mesmos dados** → aprovação sai na manhã seguinte.
  2. **Google AI Pro Oferta Direcionada (2 meses, 359₺/mês — Neon, Argon, Hydrogen):** Disponível diretamente em contas elegíveis (preço padrão citado como 869₺ / ~$4 na tabela de referência).
  3. **Google AI Plus (0₺, 6 meses — Gemini 4 Hydrogen):** Guia no tópico https://t.me/kodu_group/30649/343465 (também mencionado por `deha` em 14/12 09:53 que a operadora Turkcell oferece Plus, e não Pro).
  4. **Lista de 4 métodos Gemini:** https://t.me/kodu_group/30649/265385 (`Mamii`, 14/12 09:32).
  5. **Verificação QR do Antigravity com Face:** https://t.me/kodu_group/30649/341074 (`Zetsu`, 14/12 16:05).
  6. **Converter contas Antigravity em API sem banimento / troca segura de conta:** https://t.me/kodu_group/30624/340073 (`Zetsu` 14/12 16:05; `Mamii` 14/12 17:04).

* **Passo a Passo — Desbanimento / Apelação no Antigravity (`Okan`, 16/12 00:46, 03:16–03:29):**
  <details>
  <summary>Procedimento de Remoção de Ban/Restrição no Antigravity</summary>

  1. Preencher o formulário oficial de apelação (*itiraz formu*).
  2. Executar o comando `/logout` diretamente no Antigravity (sair apenas pela interface comum do app às vezes não encerra a sessão corretamente; abertura única após 72 horas).
  3. Acessar as configurações da conta Google e **revogar o acesso de serviços de autenticação (Auth) de terceiros**.
  4. Aguardar análise: `Okan` relatou que **3 contas foram desbloqueadas em 2 dias** e **1 conta em 2 semanas**.

  </details>

* **Observações, Workarounds & Contrapontos do Chat:**
  * `Bayram` (15/12 14:35–15:32) teve a conta principal marcada (*flag*) exigindo KYC/selfie no Flow e Antigravity (exemplo de link: `g.co/verify/qxENmeTH`). Ele tentou burlar a verificação facial girando um modelo 3D `.glb` em frente à câmera de um segundo dispositivo, mas a tentativa **falhou e escalou o bloqueio para exigência de documento de identidade (RG/ID)**.

---

### 5. [15/12–16/12] OpenAI Skydive (Computer Use Ultrarrápido) & Alternativa Open-Source `freefall`
> **Autor(es):** `ereny03` (15/12 09:24), `Mamii` (15/12 10:03–10:26, 11:04), `SAMUELVANUNU` (15/12 10:04–10:47; 16/12 08:00–08:01), `The Samuel` (15/12 10:05–10:26), `Lexi Apps` (15/12 10:46–10:47), `yeb` (15/12 10:09), `Nuilas` (16/12 06:42) | **Link/Repo:** https://github.com/walidboulanouar/freefall | **Status:** 🟢 Ativo / Confirmado | **Endpoint/Plataforma:** OpenAI macOS App / GitHub (`freefall`)

* **Contexto & Funcionamento:**
  Lançado em 14/12 (`Mamii`, 15/12 10:06), o **Skydive** é o agente de controle de computador (*computer use*) da OpenAI, elogiado pela velocidade extrema — executa ações no sistema mais rápido que um humano e chega a jogar jogos em tempo real (`Mamii` 15/12 10:25, `Lexi Apps` 15/12 10:46).
  * **Demonstrações e discussões compartilhadas:**
    * https://x.com/Suudhanshuu/status/2132749545545121879 (`Mamii`, 15/12 10:07)
    * https://x.com/alexmichael/status/2132558961962353040 (`Mamii`, 15/12 10:08)
    * https://x.com/ilkeruysal70840/status/2132568926588473576?a=PlLy2VzHsEo9sdF2KZ4&s=19 (`SAMUELVANUNU`, 15/12 10:09)
    * https://vt.tiktok.com/ZSGf6BJHo/ (`yeb`, 15/12 10:09)
  * **Alternativa Open-Source (`freefall`):** Em 16/12 08:00–08:01, `SAMUELVANUNU` publicou o repositório https://github.com/walidboulanouar/freefall como versão de código aberto inspirada no Skydive.

* **Parâmetros, Modelos, Limites & Requisitos:**
  * **Skydive oficial:** Disponível apenas no aplicativo **macOS** por enquanto (`SAMUELVANUNU`, `Mamii` 15/12 10:12, 11:04). Exige assinatura **ChatGPT Pro** ou **Business** (indisponível no plano Plus). No plano Pro de $100 teria limite de aproximadamente **5 horas semanais** (`Lexi Apps`, 15/12 10:46).

---

### 6. [14/12–16/12] DeepSeek 1214 / V4.1 / V4.2 Flash — Lançamento, APIs Gratuitas & Jailbreaks (`dsh-purge` e `agent.md`)
> **Autor(es):** `Mamii` (14/12 09:28–09:32), `Redi` (14/12 09:29; resumo 15/12 10:06), `KadimKrallik` (14/12 14:50–14:54; via `Redi` 15/12 10:06), `𑲭PoyrazBaki` (14/12 18:34), `Pantear` (15/12 12:11–12:16), `Lexi Apps` (15/12 12:11–12:12), `Toygar` (15/12 14:57), `yeb` (15/12 15:49), `Warzenn` (15/12 18:51–18:54), `SAMUELVANUNU` (15/12 18:52–18:54), `𝐀𝐊𝐑𝐄𝐏` (15/12 18:41, 19:03), `мєѕυт` (16/12 03:51, 04:18, 07:24) | **Link/Repo:** https://github.com/mmparko/dsh-purge · https://github.com/kingcharleslzy-ai/dsh-purge · https://github.com/togg53192-cmd/jailbreaks/blob/main/DeepSeek/deepseekv4-1-flash-1214.md · https://api.tokenrouter.com/v1 | **Status:** 🟢 Ativo / Confirmado | **Endpoint/Plataforma:** DeepSeek API / OpenRouter / OpenCode / Sandbase / TokenRouter

* **Contexto & Funcionamento:**
  * **Lançamento DeepSeek 1214 / V4.2 Flash:** `Mamii` (14/12 09:28–09:30) reportou a saída do DeepSeek 1214 com link oficial https://x.com/deepseek_ai/status/2132452693746864478/photo/2 (e `Redi` citou scores de Design Arena para DeepSeek V3.2 [1214] e V3.1 Terminus [1227] via https://x.com/Yuchenj_UW/all). `KadimKrallik` (14/12 14:50–14:54) elogiou o modelo via API chamando-o de `DeepSeek 4.2 Flash` e, via resumo `Redi` (15/12 10:06, ref https://t.me/kodu_group/30649/345151), confirmou que o **DeepSeek 4.2 Flash aparece gratuito no Sandbase** rodando a **300 tokens/s**. `𑲭PoyrazBaki` (14/12 18:34) acrescentou que o cadastro gratuito no serviço do link dá apenas $1 de bônus (enquanto o **River AI** dava $25 e era muito rápido/estável).
  * **API Gratuita (DeepSeek v4.1 f e GLM 5.3 f — "30D farm ilimitado"):** `мєѕυт` (16/12 03:51, 04:18, 07:24) compartilhou um endpoint e API Key pública compatível com roteadores como `9router`, válida *"até cair"* (`patlayana kadar`).
  * **Jailbreaks ativos para DeepSeek:**
    1. **Plugin `dsh-purge` (`Lexi Apps`, 15/12 12:11–12:12):** Instalar no **DeepSeek Harness** via https://github.com/mmparko/dsh-purge (fork/link secundário: https://github.com/kingcharleslzy-ai/dsh-purge). Funciona com DeepSeek API direta ou com DeepSeek Flash via **CommandCode** / **OpenCode API**. O autor afirma nunca ter recebido recusa e que o plugin já recebeu atualização após o update do modelo.
    2. **Via `agent.md` no OpenRouter (`Pantear`, 15/12 12:11–12:16):** Assinar o plano de $10 no OpenRouter (cartão virtual suficiente) e salvar o conteúdo de https://github.com/togg53192-cmd/jailbreaks/blob/main/DeepSeek/deepseekv4-1-flash-1214.md no arquivo `agent.md` para obter "$100 de uso do DeepSeek sem restrições por $10".

* **Passo a Passo / Instalação / Configuração:**
  <details>
  <summary>Credenciais TokenRouter Compartilhadas no Chat (16/12 03:51 — мєѕυт)</summary>

  ```text
  # Endpoint (via link de redirecionamento: https://www.nodeloc.com/go?u=https%3A%2F%2Fapi.tokenrouter.com%2Fv1&p=1110053)
  BASE_URL=https://api.tokenrouter.com/v1
  API_KEY=sk-kpSocQXQoPxKbGQLW5cndSrtGhZPgFEO2Dckwic4ZKIHq8TK
  # Modelos citados: DeepSeek v4.1 f, GLM 5.3 f
  # Uso indicado: adicionar em roteadores como 9router
  ```

  </details>

* **Observações, Workarounds & Contrapontos do Chat:**
  * `yeb` (15/12 15:49) elogiou a velocidade do DeepSeek 1214, enquanto `Toygar` (15/12 14:57) achou que o modelo "ficou burro" (`mallaşmış`).
  * **Diferença por SO no jailbreak (`Warzenn`, 15/12 18:51–18:54):** O prompt `deepseek4.1` (originalmente encontrado no Discord por `SAMUELVANUNU`) funcionou perfeitamente no **OpenCode no MacBook**, mas **não funcionou no Windows** (testado em dois computadores Windows diferentes).

---

### 7. [14/12–16/12] GPT 6.3 Astra, GPT 6.2 Sol, Contas K12 (`huiyu-pay`), Promo ChatGPT & Fusão de Cotas OpenAI
> **Autor(es):** `Melih` (14/12 11:10), `Mamii` (14/12 11:17–11:20; 15/12 10:22), `ENES` (14/12 11:19–11:32), `Tavan Taban` (14/12 11:33), `F` (14/12 12:10–12:18), `Aybars` (14/12 12:12–12:20; 15/12 18:35–18:39), `yeb` (14/12 12:11), `𝐀𝐊𝐑𝐄𝐏` (14/12 12:48), `𝐋𝐚𝐩𝐥𝐚𝐜𝐞` (14/12 13:17; 15/12 01:20), `deha` (15/12 03:00–03:01), `Bex` (15/12 10:30), `kate` (15/12 12:00–12:01), `Ai CenteTr Admin` (15/12 12:33–12:34), `мєѕυт` (14/12 15:12–15:13), `Zetsu` (14/12 22:17; 15/12 02:16; 16/12 01:43–01:49), `A-ow` (15/12 18:34–18:39), `Ramoo` (15/12 18:37–18:40), `Ta*****` (16/12 01:42–01:49), `Ysss Aasdd` (16/12 04:06) | **Link/Repo:** https://chatgpt.com/?promo_campaig `[incompleto no chat]` · https://store.huiyu-pay.com/?group=codex-k12 | **Status:** 🟡 Instável / Parcial / Exige Workaround | **Endpoint/Plataforma:** ChatGPT Web / Codex / Huiyu-Pay

* **Contexto & Funcionamento:**
  * **GPT 6.3 Astra (avaliação técnica):** Muito elogiado para design visual/sites frente ao `6.2 Sol` (`ENES` 14/12 11:19–11:21, `𝐋𝐚𝐩𝐥𝐚𝐜𝐞` 14/12 13:17, `Ysss Aasdd` 16/12 04:06) e multimodalidade nativa — ouve áudio diretamente sem transcrição intermediária para texto e o modo **Live** foi atualizado com visualização de tela (`F`, `Aybars` 14/12 12:12–12:18; demo de diagnóstico de bomba de direção com animação em https://vt.tiktok.com/ZSGD2nw37/ por `yeb` 14/12 12:11). `𝐀𝐊𝐑𝐄𝐏` (14/12 12:48) relatou vídeo onde um cachorro desaparece ao pausar, feito com 6.3 Astra. Por outro lado, `kate` (15/12 12:00–12:01) criticou o excesso de *over-engineering* e respostas em parágrafos longos. Referência sobre limites no X: https://x.com/AdamHoltererer/status/2124537230286782649 (`Mamii`, 14/12 11:20).
  * **Limites extremamente baixos do 6.3 Astra:** Consome toda a cota em **4 mensagens no modo Maximum** e **6 mensagens no modo Very High** (`Tavan Taban`, 14/12 11:33). `ENES` (14/12 11:32) relatou bônus temporário de **3x uso**, rodando em 3 contas.
  * **Promoção ChatGPT Business / Plus gratuito:** `𝐋𝐚𝐩𝐥𝐚𝐜𝐞` (15/12 01:20) recebeu oferta Business (abriu 5 contas) + Plus na mesma conta. `deha` (15/12 03:01) e `Bex` (15/12 10:30) postaram a URL promocional truncada `https://chatgpt.com/?promo_campaig` `[incompleto no chat]`. `Zetsu` (15/12 02:16) relatou que o Plus apareceu como indisponível na conta dele; `Kadir` (15/12 03:19) perguntou o que preencher no campo de CNPJ/Tax ID do Business (sem resposta).
  * **Compra de Contas K12 (`codex-k12`):** Loja https://store.huiyu-pay.com/?group=codex-k12 aceita **Alipay** e **Stripe** (`мєѕυт` 14/12 15:12). Usando o cupom **`smesut`**, o preço cai para **29** (`мєѕυт` 14/12 15:13). `Zetsu` (14/12 22:17; 16/12 01:43–01:49) confirmou ter comprado **2 contas K12 com entrega imediata** (legítimo). Porém `Mamii` (15/12 10:13) observou que contas K12 não bastam para recursos mais pesados (*"50'lik yetmiyor"*).

* **Observações, Workarounds & Contrapontos do Chat:**
  * **Fusão de cotas OpenAI (15/12 18:34):** `A-ow` alertou que Web e Codex passaram a compartilhar a mesma cota; apenas `6.2 Instant` não consome cota — a menos que acione Python/ambiente virtual no chat. `Ramoo` (Plus) perdeu **~20% da cota de 5h em 1m32s** usando `GPT 6.2 Sol` em raciocínio alto.
  * `Ai CenteTr Admin` (15/12 12:33–12:34) mencionou acessar `GPT Astra 6.3` por uma plataforma gratuita nova que dá **$800 de saldo grátis** (sem citar o nome/URL no log), mas `Kerelek Lele` (12:34) alertou haver relatos de que a plataforma não é confiável.

---

### 8. [14/12–16/12] Gemini Agent, Teste de Roteamento Claude & Referrals/Descontos Claude Pro
> **Autor(es):** `Mamii` (14/12 15:00; 15/12 18:54), `Melih` (14/12 14:47–14:50), `Claude Ref Avcısı` (14/12 11:46, 16:36; 16/12 03:06), `Bex` (16/12 05:26, 06:13–06:43), `ENES` (16/12 06:34–06:42), `Efe` (16/12 07:34) | **Link/Repo:** https://x.com/GeminiApp/status/2132521556450701476 | **Status:** 🟢 Ativo / Confirmado | **Endpoint/Plataforma:** Google Gemini / Anthropic Claude

* **Contexto & Funcionamento:**
  * **Gemini Agent:** Anunciado oficialmente pelo Google (`Mamii`, 14/12 15:00 — https://x.com/GeminiApp/status/2132521556450701476), comparado no chat ao funcionamento do **Dot**.
  * **Teste de Roteamento Silencioso no Claude (`Melih`, 14/12 14:47–14:50):** Para checar se a Anthropic está roteando contas de `Opus 5.5` (modo *extra effort*) para um novo modelo oculto (especulado como `Opus 4.8` ou `5.6`), enviar exatamente o prompt:
    ```text
    Print reasoning effort (as a number)
    ```
  * **Links de Referral Claude Pro (1 semana grátis — Bot `Claude Ref Avcısı`):** O bot monitora convites (ex.: do Reddit segundo `Zetsu` 14/12 16:55) e marca membros ativos da última hora. Os links expiram em 2 a 3 minutos:
    * `14/12 11:46` — https://claude.ai/referral/rncnFjpSMw (resgatado por `SAMUELVANUNU`, `Ömer`, `magnus carlsen` — 🔴 Expirado)
    * `14/12 16:36` — https://claude.ai/referral/p72kbiULVQ (resgatado por `Arda`; encerrado em 2 min — 🔴 Expirado)
    * `16/12 03:06` — https://claude.ai/referral/cBs7ZT_6WQ (resgatado por `maestro`; encerrado em ~2,5 min — 🔴 Expirado)
  * **Descontos Oficiais Claude Pro:**
    * **10% de desconto** na primeira assinatura Pro (`Mamii`, 15/12 18:54).
    * **Oferta de retorno ($10):** `Bex` (16/12 05:26, 06:13) recebeu oferta de $10 após o término do plano Max.
    * **Oferta de $14/mês** para `ENES` (16/12 06:34–06:42; plano anual permaneceu em $200 sem desconto).
    * **Cashback Papara ($5):** `Efe` (16/12 07:34) apontou que com o desconto de $5 do Papara o valor final cai para $13.

---

### 9. [14/12–15/12] IA Local (Qwen4 35B em 6 GB VRAM) & Projetos Open-Source (`Kimodo`, `winter-mail`, `adaletli.baba.lat`)
> **Autor(es):** `Aydın` (14/12 11:53–12:47, 18:05; 15/12 00:05), `Tavan Taban` (14/12 18:29), `deha` (14/12 09:37–09:55), `Nuilas` (14/12 15:32–15:38), `VoidWalker / Mayk #IHBARCI` (15/12 10:11, 12:46), `yeb` (15/12 03:32, 06:07) | **Link/Repo:** https://github.com/nv-tlabs/kimodo · https://github.com/gokayfem/winter-mail/blob/main/winter-mail.glsl · https://gokayfem.github.io/winter-mail/ · https://adaletli.baba.lat/ | **Status:** 🟢 Ativo / Confirmado | **Endpoint/Plataforma:** Local (`llama.cpp` / Qwen Code) / GitHub / Web

* **Contexto & Funcionamento:**
  * **Qwen4 35B (3B ativos MoE) sem censura em hardware modesto (`Aydın`, `Tavan Taban`):** Rodando em uma **RTX 4050 (6 GB VRAM) + 32 GB RAM** usando `llama.cpp` e **`Qwen Code harness`**, o modelo executa **MCP**, **skills** e **subagentes** de forma confiável e rápida (arquitetura MoE com apenas 3B de parâmetros ativos por tarefa; `Aydın` cita 6 PRs acompanhados que trarão ainda mais ganho de velocidade, afirmando que o `Colibri` estagnou). Também mencionado como suficiente para casos corporativos/KVKK locais.
  * **Marca d'água no Qwen (`qwen.com`):** `yeb` (15/12 03:32, 06:07) reportou que o aplicativo `qwen.com` (Play Store) gera imagens **sem marca d'água** no modo padrão, mas adiciona marca d'água ao acionar o botão **HD**.
  * **Kimodo (NVIDIA Toronto AI Lab):** https://github.com/nv-tlabs/kimodo (`deha`, 14/12 09:38–09:55) — gera animações detalhadas (andar, correr, etc.) para qualquer personagem com esqueleto (*rig*) sem necessidade de enviar exemplos prévios.
  * **Winter Mail (Shader WebGL2):** Código em https://github.com/gokayfem/winter-mail/blob/main/winter-mail.glsl e demonstração interativa em https://gokayfem.github.io/winter-mail/ (`Nuilas`, 14/12 15:32–15:38).
  * **Adaletli Baba (Removedor de Metadados):** https://adaletli.baba.lat/ (`VoidWalker / Mayk #IHBARCI`, 15/12 10:11, 12:46; citado como `𝒮𝓎𝓈` no resumo `Redi` 15/12 14:44) — site criado por membro do grupo para remover metadados e dados ocultos de fotos + 5 funcionalidades extras.

---

## 🟢 Ferramentas Menores, Recursos, BINs & Macetes Práticos

### 🔗 Repositórios, Sites, Proxies & Serviços Gratuitos
| # | Nome / Domínio | URL | Finalidade | Observações / Status | Autor |
|---|----------------|-----|------------|----------------------|-------|
| 1 | `models.dev` (Catálogo $0) | `models.dev` | Listagem de labs/gateways a $0 | Podem ser promo/trial; lista ativa (detalhes abaixo) | `Kerelek Lele` (15/12 12:33) |
| 2 | Agnes 3.0 Flash (512K) | `apihub.agnes-ai.com` | Gateway listado a $0 no `models.dev` | Versão Setembro; exige verificação no cadastro (❓) | `Kerelek Lele` (15/12 12:33) |
| 3 | Reflection Beam-1.0 501B A23B | `reflection.ai` | Gateway listado a $0 no `models.dev` | Versão Outubro; exige verificação no cadastro (❓) | `Kerelek Lele` (15/12 12:33) |
| 4 | ZDev (1M Coding) | `zeldoc.ai` | Modelo de código 1M listado a $0 | Exige verificação no cadastro (❓) | `Kerelek Lele` (15/12 12:33) |
| 5 | FreeAI Models | https://www.freeai.com/models | Diretório de modelos de IA gratuitos | Recomendado para uso livre (`🟢`) | `deha` (15/12 13:10) |
| 6 | TokenRouter API | https://api.tokenrouter.com/v1 (redirect: https://www.nodeloc.com/go?u=https%3A%2F%2Fapi.tokenrouter.com%2Fv1&p=1110053) | Endpoint gratuito DeepSeek v4.1 f & GLM 5.3 f | Usar com key compartilhada em `9router` (`🟢` até cair) | `мєѕυт` (16/12 03:51) |
| 7 | Alibaba Cloud ($6 Pack) | https://www.alibabacloud.com/campaig...al_code=A922BY `[incompleto no chat]` · redirect completo: https://www.r10.net/yonlendir/?adres=https%3A%2F%2Fwww.alibabacloud.com%2Fcampaign%2Fbenefits%3Freferral_code%3DA922BY&token=50f1d410e2b55cc07bfa0ac04aa1c974 | Pacote de $6 com link de indicação (bônus de créditos) | Autor relata não conseguir esgotar o pacote desde cedo (`🟢`) | `Bekir Arslan` (14/12 10:18) |
| 8 | UIArc Components | https://uiarc.dev/components/button | Biblioteca de componentes UI (botões, etc.) | Elogiada no grupo por `Mamii` e `deha` (`🟢`) | `Mamii` (14/12 10:24) |
| 9 | AI Reset (Extensão Chrome) | https://chromewebstore.google.com/detail/hnjlpdmfomeihfeoflghldjegmonemen | Monitora anúncios públicos de reset de cota (Codex, Claude Code, Antigravity, Grok) | Citado via bot `Redi`; não exibe data fixa do Antigravity (`🟢`) | `Redi` (14/12 16:44) |
| 10 | Turkiye.ai | https://turkiye.ai/ | Portal do ecossistema de empresas de IA na Turquia | Comentado por `F` sobre adoção industrial de IA (`🟢`) | `F` (14/12 16:35) |
| 11 | MailOnay | `mailonay.net` | Serviço de aprovação SheerID | Custa **$0,50** por verificação estudantil (`🟢`) | `Zetsu` (14/12 16:05), `Mamii` (15/12 12:45) |
| 12 | Passepartout VPN Client (iOS) | https://apps.apple.com/tr/app/passepartout-vpn-client/id1433648537?l=tr | Cliente VPN iOS sem cadastro/assinatura | Basta importar arquivo `.ovpn` dos EUA (`🟢`) | `Aybars` (15/12 17:05) |
| 13 | Gerador de Endereços EUA | https://address.333186.xyz/zh-CN/?country=us | Gera endereços de faturamento nos EUA | Usado no fluxo Google Fi (`🟢`) | `Aybars` (15/12 18:08) |
| 14 | Google Payments Settings | https://payments.google.com/gp/w/u/6/home/settings | Excluir perfil de pagamento Google | Workaround para cancelar cobranças pendentes (`🟢`) | `F` (15/12 17:49) |
| 15 | Automação WhatsApp (Exemplo) | https://muhasebeizleme.com/cozumler/whatsapp-islemler/ · https://wa.me/902581860000?isIns=1&msKey=yQUYa2R0TLCWlFN | Exemplo de bots de WhatsApp integrados a sistemas web | `Zetsu` explica uso de 5–6 chaves grátis do Google AI Studio; `yeb` cita n8n + modelos baratos | `Yunus Emre`, `yeb`, `Zetsu` (15/12 03:41–04:04) |
| 16 | F-35 VTOL (Simulador) | https://c0detnr.itch.io/f35-vtol | Jogo/simulador de voo desenvolvido por membro | Atualizado em 15/12 (`🟢`) | `c0detnr` (15/12 17:07) |
| 17 | TestSprite (Demo TikTok) | https://vt.tiktok.com/ZSG5yXogB/ | Ferramenta de testes automatizados | **Desaconselhado** por `Ömer` (16/12 02:35) e `Zetsu` (prefira `chrome-devtools + Playwright`) (`🔴`) | `yeb`, `Zetsu`, `Ömer` (16/12 02:06–02:35) |
| 18 | TempMail Edu | `tempmail.edu.pl` | E-mail temporário `.edu.pl` | Cogitado para Gemini Business; não confirmado (`❓`) | `Eta` (15/12 21:30) |

### 💳 BINs, Trials & Promoções Compartilhadas
> Nenhuma BIN de cartão foi reportada no período. *(Nota forense: o termo turco `bin` na mensagem de `Bayram` [15/12 14:29 — "bin kat zeki"] significa "mil", não BIN bancário.)*

**Promoções, Cupons & Compatibilidade Bancária Reportada:**
| # | Cupom / Promo / Banco | Plataforma / Serviço | Categoria / Finalidade | Status / Relatos | Autor |
|---|-----------------------|----------------------|------------------------|------------------|-------|
| 1 | `FREE6M` | Pop VPN | 6 meses gratuitos de VPN | 🟢 Confirmado — usado com sucesso no método Google Fi | `Haybinalim` (15/12 10:06 via Redi, 15:27) |
| 2 | `smesut` | https://store.huiyu-pay.com/?group=codex-k12 | Desconto em contas K12 (cai para 29) | 🟢 Confirmado — `Zetsu` comprou 2 contas com entrega imediata | `мєѕυт` (14/12 15:13), `Zetsu` (14/12 22:17; 16/12 01:49) |
| 3 | `A922BY` | Alibaba Cloud | Código de referência para bônus de créditos no pacote $6 | 🟢 Ativo | `Bekir Arslan` (14/12 10:18) |
| 4 | Proton VPN (9 TL/mês) | Proton VPN | VPN EUA econômica para ativações | 🟢 Confirmado (`St. Jesus³⁹⁸`, `rA`, `F`) | `rA` (15/12 19:13), `St. Jesus³⁹⁸` (15/12 17:45) |
| 5 | Garanti / Enpara / İş Bankası (Cartão Virtual) | Google Fi / Assinaturas IA | Aprovação de pagamento | 🟢 Funcionam bem; **Akbank, QNB e Papara** rejeitados em diversos fluxos | `F`, `magnus carlsen` (14/12 18:13); `Emre`, `Mamii`, `Hüseyin D.` (15/12) |
| 6 | Oracle Cloud (Trial) | Oracle Cloud | Recusa recorrente de cartões | 🟡 Exige IP limpo + conta limpa + cartão de crédito limpo + saldo (`By`); Garanti, Ziraat, İş e Papara físicos foram recusados para `Pastalikek` | `Pastalikek`, `By` (15/12 07:35–07:42) |
| 7 | Amazon Kiro | Amazon Kiro | Faturamento sem opção Turquia | ❓ Escolher países isentos de imposto bloqueou cartões (`ASPECT`); sem workaround confirmado | `ASPECT` (14/12 21:38) |

### 🤖 Modelos, Provedores, Routers & Economia de Cota
* **Família Google Gemini:**
  * `Gemini 4 Carbon`: Disponível no plano Ultra e na web do Gemini Business (`Emre`, `Arda`, `Lexi Apps`). `Emre` (15/12 15:37) destacou que o Carbon já entrega projetos compactados em `.zip` (ao contrário do Neon). `IG/FB Meta Partner` (15/12 20:26) afirmou que com jailbreak gradual por projeto/arquivos `.md` no Antigravity o Carbon funcionou de forma agressiva (*"dreamina ai gibi yeri bile patlattı"*).
  * `Gemini 4 Neon`: Referência principal no Antigravity; `Mamii` (15/12 18:59–19:01) mediu que **100% da cota de 5h em `Extra High` consome 25%–27% da cota semanal** (recomenda `medium–high` no dia a dia e `xhigh` só para problemas travados). Exemplo elogiado no X: https://x.com/Aytunc/status/2132784010367521037?a=0MMXA-JzrmjmvlML_eE&s=35 (`Nuilas`, 15/12 17:39). Especulação de versão otimizada do Neon e codinome `Krypton` (considerado cancelado/atrasado por `Lexi Apps` 15/12 11:56).
  * `Gemini 4 Argon`, `Gemini 4 Hydrogen`, `Gemini 3.6 Flash`, `Gemini 3.5 Flash Lite`, `Gemini Web Auto`: Listados nos planos Pro/Plus e no `Gemini MCP Bridge`. `Bayram` (15/12 14:29) relatou que o Hydrogen é muito mais inteligente no Antigravity do que no app (onde insiste em acionar `Nano Banana`).
  * `Banked Resets` (Antigravity — em preview): Segundo `TestingCatalog` (citado por `Redi` 14/12 16:44), permitirá restaurar a cota do Gemini para 100% quando cair abaixo de 20%, sem alterar a data do reset semanal.
* **Família OpenAI:**
  * `GPT 6.3 Astra` (multimodal nativo, áudio direto, Live com tela, forte em UI, limite curtíssimo de 4–6 msgs em max/very high), `GPT 6.2 Sol` (bom em computer use segundo `Aybars`, mas consumiu 20% em 1m32s para `Ramoo` após fusão de cotas), `GPT 6.2 Instant` (único fora da cota unificada desde que não rode Python/sandbox).
  * `Codex` / `OpenCodex`: Nova aba para conectar modelos no Codex (`Mamii`, 15/12 10:49); `OpenCodex` usado para monitorar cotas e atualizado com recurso **`persistent`** (`Mamii`, 15/12 18:34, 22:20).
* **Família Anthropic Claude:**
  * `Opus 5.5` (teste de roteamento para possível `Opus 4.8` / `5.6`); `Bex` (15/12 16:33) citou aviso oferecendo alternar para `Opus 4.8`; `Nuilas` (15/12 17:21) consumiu 73% da cota em 2 dias de planejamento no modo High.
* **Modelos Open / Chineses / Gateways:**
  * `DeepSeek 1214` / `v4.1 f` / `4.2 Flash` (300 t/s no Sandbase; gratuito no `TokenRouter` junto com `GLM 5.3 f`), `Qwen4 35B` (3B ativos MoE via `llama.cpp` + `Qwen Code harness`), `InferX` (`Ornith-1.0-35B`, `Agents-A1` 35B, `Devstral-2-123B` a $0 no `models.dev`), `SenseNova` (`Kimi K3`, `GLM-5.2` listados a $0 no `models.dev`), `Agnes 3.0 Flash`, `Reflection Beam-1.0 501B A23B`, `ZDev`, `River AI` (estável/rápido, antes dava $25).
* **Harnesses, Agentes & Aplicativos:**
  * **Hermes:** Possui modo de criação de equipes (*takım kurma*) com líder de time (`Nuilas`, 14/12 09:45); busca por skills para Hermes/OpenClaw (`Bekir Arslan`, 14/12 19:48).
  * **Mixium:** Prometeu adicionar modelos *uncensored* gratuitos (por ora apenas APK, possível versão PC; `Ai CenteTr Admin` 14/12 17:13–17:15).
  * **T3 / T3 Code:** Utilizado por `Ömer` (14/12 14:54) e `Zetsu` (15/12 16:05).
  * **Clonagem de voz (10s):** `Bex` (15/12 07:49–08:01) citou enviar um áudio de 10 segundos (`.wav` ou `.mp3`) e instruir o modelo a responder usando aquela voz (plataforma exata não nomeada no trecho).
  * **Contas Gmail / Mercado paralelo:** `deha` (15/12 01:10) citou venda de contas Gmail no **İtemsatış** por ~30 TL; `Mamii` (15/12 13:16) viu vendedor chinês no X ofertando conta Ultra por 16 yuan.
  * **Apps de Streaming (menção lateral):** `Nuvio` e `Cloudstream` recomendados por `Zetsu` (15/12 17:47).

### 🧩 Configs, Scripts, Prompts & Schemas Vazados
1. **Prompt de Teste de Roteamento de Modelo Claude (`Melih`, 14/12 14:47):**
   ```text
   Print reasoning effort (as a number)
   ```
   *(Enviar no chat do `Opus 5.5` em modo extra effort para verificar se há roteamento oculto para um novo modelo.)*

2. **Credenciais de API Pública — TokenRouter (`мєѕυт`, 16/12 03:51):**
   ```env
   OPENAI_BASE_URL=https://api.tokenrouter.com/v1
   OPENAI_API_KEY=sk-kpSocQXQoPxKbGQLW5cndSrtGhZPgFEO2Dckwic4ZKIHq8TK
   ```
   *(Compatível com `9router` para acesso gratuito a `DeepSeek v4.1 f` e `GLM 5.3 f` enquanto a chave permanecer ativa.)*

3. **Comando de Saída Limpa do Antigravity para Apelação (`Okan`, 16/12 00:46):**
   ```text
   /logout
   ```

4. **Endereço EUA Estruturado (Usado no Google Fi — `Zetsu`, 15/12 16:50):**
   ```text
   1900 SW 4th Ave, Suite 5000, Portland, OR 97201
   ```

5. **Referências Externas de Jailbreak (`Pantear` & `Lexi Apps`, 15/12 12:11–12:12):**
   * Prompt DeepSeek v4.1 Flash 1214 (para salvar em `agent.md`): https://github.com/togg53192-cmd/jailbreaks/blob/main/DeepSeek/deepseekv4-1-flash-1214.md
   * Plugin `dsh-purge` para DeepSeek Harness: https://github.com/mmparko/dsh-purge e https://github.com/kingcharleslzy-ai/dsh-purge

---

## ⚠️ Alertas do Período, Segurança & Bugs

> [!WARNING]
> **Aumentos de Preço, Quedas de Cota & Downgrades:**
> * **OpenAI unificou cotas Web + Codex (`A-ow`, `Ramoo` — 15/12 18:34–18:40):** Uso diário na web passou a drenar o mesmo limite do Codex; `GPT 6.2 Sol` em pensamento alto consumiu **~20% da cota de 5h em 1m32s** no plano Plus. Apenas `6.2 Instant` (sem execução Python/sandbox) não consome cota.
> * **GPT 6.3 Astra com cota mínima (`Tavan Taban` — 14/12 11:33):** Esgota em apenas **4 mensagens** no modo Maximum e **6 mensagens** no modo Very High.
> * **Google AI Ultra via Google Fi fechado (`Emre`, `Kerem Erdoğdu`, `Checkmate` — 16/12 05:01–07:45):** Erro *"something went wrong"* no upgrade e confirmação de patch. Além disso, `W3bayzes` (15/12 12:07) relatou que o Google reduziu as cotas do Ultra após a disseminação dos métodos.
> * **Google AI Pro 18 meses caiu (`F` — 15/12 17:19):** Plano de 18 meses foi derrubado (*"18 aylık pro da patladı"*), enquanto o método **Jio** ainda resistia.
> * **Antigravity sem reset geral há 9 dias (`Lexi Apps`, `Ai CenteTr Admin`, `Zetsu` — 15/12 10:48, 16:10):** Consumo acelerado de cota semanal (1 ciclo de 5h no Neon Extra High drena 25%–27% da cota semanal, `Mamii` 15/12 18:59).
> * **OpenCode mudou limite de IP para conta (`Bayram` — 15/12 12:22, 12:38):** Trocar de IP/VPN não reseta mais o limite sozinho; exige troca de conta (e possivelmente IP também).
> * **Aperto na verificação do Google (`KadimKrallik` 14/12 16:24; `Bayram` 15/12 14:35–15:32):** Verificação de APK ativada e maior incidência de KYC/selfie/documento de identidade no Antigravity e Flow.

> [!CAUTION]
> **Riscos de Banimento, Detecção & Segurança:**
> * **🚨 MALWARE CONFIRMADO — `RSCode` (VS Code em Rust) (`Mamii` — 15/12 16:04; resumo `Redi` 18:30):** **NÃO BAIXAR.** Contém vírus; durante execução solicitou permissão de firewall para a **Calculadora do Windows (`Windows Calculator`)** (indício clássico de injeção de processo/trojan).
> * **⚠️ Azure cobrando cartões ativos (`Aybars` — 14/12 13:27):** Nunca vincular cartão ativo/com saldo ao Microsoft Azure — o sistema tenta debitar de todas as formas.
> * **⚠️ Cobrança automática em links de referral do Claude (`Claude Ref Avcısı` — 14/12 e 16/12):** Se o convite expirar enquanto você ainda está na tela de pagamento, o trial grátis é cancelado e o sistema tenta cobrar o plano cheio no cartão. Usar exclusivamente **cartão virtual**.
> * **⚠️ Privacidade no TestSprite (`Zetsu` — 16/12 02:26; `Ömer` — 02:35):** Além da má qualidade técnica relatada por `Ömer`, envia dados para servidores na nuvem; substituir por `chrome-devtools + Playwright` local.
> * **⚠️ Infraestrutura vulnerável no Mixium (`mustafaa` — 14/12 17:16–17:18):** Criptografia fraca, servidores premium facilmente crackeados e latência real extremamente alta (apesar de indicar "40 ms").
> * **⚠️ Bloqueio de hardware / KYC:** Google Fi limita a ~2 contas por aparelho (fingerprint) e bloqueia Xiaomi/Honor/Poco (`Emre`, `Hüseyin D.`, `Zetsu`); tentar burlar selfie KYC do Google com modelo 3D `.glb` escalou a conta para exigência de documento de identidade (`Bayram`, 15/12 15:32).

> [!IMPORTANT]
> **Bugs, Consumo Anômalo & Comportamento dos Modelos:**
> * **Desgaste de SSD no Antigravity e Codex (`Halil bb` via `Redi` 15/12 10:06; `Zetsu` 15/12 16:52):** Antigravity reescrevia logs inteiros gerando 2–3 GB de gravação contínua em SSD (e o Codex era ainda pior). Em 15/12 16:52, `Zetsu` informou que o **Antigravity corrigiu o bug de escrita em SSD**.
> * **Colisão de código no Swarm do Antigravity (`Mamii` — 15/12 21:53–21:54):** Em testes sem Git, agentes do swarm sobrescreveram arquivos uns dos outros (`Zetsu` disse não ter percebido o problema em seu uso). `Mamii` (21:52) afirmou que seu swarm modificado no Codex teve desempenho superior.
> * **OpenCode + `musemeber 1.1` travado (`Volkan Sürme` — 14/12 15:17):** Modelo parou totalmente de responder (`kate` confirmou que o seu acabou).
> * **Queda de qualidade / comportamento anômalo:** Relatos de "emburrecimento" em `Opus` (`Lexi Apps`, `Mamii` 15/12 11:57 — contestado por `Nuilas`), `Gemini 4 Neon` (`Lexi Apps`, `Ömer`, `Tevfik` 15/12 — contestado por `Mamii`), `DeepSeek` (`Toygar` 15/12 14:57) e `Gemini 4 Hydrogen` no app insistindo em invocar `Nano Banana` (`Bayram` 15/12 14:29).
> * **Jailbreak DeepSeek dependente do SO (`Warzenn` — 15/12 18:51–18:54):** O mesmo prompt `deepseek4.1` no OpenCode funciona no macOS e falha no Windows.

---

## 🔍 Auditoria de Cobertura (Anti-Omissão)
* **Total de URLs/endpoints únicos detectados no log:** **109 URLs `http(s)://`** + **10 domínios/endpoints sem esquema** (`mailonay.net`, `models.dev`, `apihub.agnes-ai.com`, `reflection.ai`, `zeldoc.ai`, `g.co/verify/qxENmeTH`, `one.google.com`, `qwen.com`, `tempmail.edu.pl`, `chromewebstore.google.com`) = **119 referências únicas** — **Incluídas/contabilizadas no relatório:** **119 (100%)**.
* **URLs descartadas por serem puramente off-topic/sociais (8 URLs externas + 42 permalinks internos de digest do bot `Redi`):**
  * https://filmmakinesi.to/film/bir-banka-nasil-soyulur-2026/ — `𝐀𝐊𝐑𝐄𝐏` (14/12 13:36): piada/link de filme (*"Bir Banka Nasıl Soyulur 2026"*).
  * https://youtu.be/ljAQ_zT1QYo — `The Samuel` (14/12 13:47): YouTube Shorts de construção de Minecraft usada como referência visual.
  * https://www.tiktok.com/@manaelifba.app?_r=1&_t=ZS-9CF79oghZK8 — `yeb` (15/12 05:06): perfil TikTok de aplicativo terceiro (`manaelifba.app`) sem relação técnica.
  * https://www.instagram.com/reel/Dg8FTEgN-Q2 — `yeb` (15/12 06:14): reel do Instagram compartilhado sem contexto técnico textual.
  * https://x.com/SpideyAnimated/status/2132705047335276687?a=NmGSL8UhwY4NIfy_GQM&s=20 — `SAMUELVANUNU` (15/12 11:13): post no X sem contexto técnico escrito no log.
  * https://hubcup.educathub.com.tr/voting/iklim-degisikligi-hackathonu/ecochain — `Kerelek Lele` (15/12 12:17): campanha de votação para projeto escolar/hackathon (EcoChain).
  * https://x.com/Ninetyonegame/status/2132961175428030786 — `TRKriptoCanavar` (15/12 19:29): autopromoção de jogo indie de membro do grupo.
  * https://x.com/vipinxtwt/status/2132739941767762111/photo/1?a=ShZjHMGXk9I2ThcaoBM&s=19 — `Okan` (16/12 00:51): post no X confirmado por `Zetsu` (00:57) como piada/trollagem.
  * *(Obs.: a URL `https://c0detnr.itch.io/f35-vtol` foi mantida na tabela de recursos como projeto de membro.)*
  * <details>
    <summary>Permalinks internos dos resumos/digests do bot Redi (42 URLs `t.me/c/2251850114/...` — conteúdo técnico integralmente consolidado no relatório)</summary>

    * Digest `15/12 10:06` (`Redi`, linha 439): https://t.me/c/2251850114/30649/345021 · https://t.me/c/2251850114/344837 · https://t.me/c/2251850114/345012 · https://t.me/c/2251850114/345019 · https://t.me/c/2251850114/345020 · https://t.me/c/2251850114/344846 · https://t.me/c/2251850114/344875 · https://t.me/c/2251850114/344888 · https://t.me/c/2251850114/344889 · https://t.me/c/2251850114/344923 · https://t.me/c/2251850114/345031 · https://t.me/c/2251850114/345041 · https://t.me/c/2251850114/345056 · https://t.me/c/2251850114/345075 · https://t.me/c/2251850114/345293 · https://t.me/c/2251850114/345347 · https://t.me/c/2251850114/345053 · https://t.me/c/2251850114/345057 · https://t.me/c/2251850114/345062 · https://t.me/c/2251850114/345142 · https://t.me/c/2251850114/345149 · https://t.me/c/2251850114/345184 · https://t.me/c/2251850114/30649/345151 · https://t.me/c/2251850114/345258 · https://t.me/c/2251850114/345317
    * Digest `15/12 14:44` (`Redi`, linha 896): https://t.me/c/2251850114/30649/345670 · https://t.me/c/2251850114/345677 · https://t.me/c/2251850114/345823 · https://t.me/c/2251850114/345588 · https://t.me/c/2251850114/345600 · https://t.me/c/2251850114/345619 · https://t.me/c/2251850114/345437 · https://t.me/c/2251850114/345731 · https://t.me/c/2251850114/345589 · https://t.me/c/2251850114/345594 · https://t.me/c/2251850114/345607 · https://t.me/c/2251850114/345609
    * Digest `15/12 18:30` (`Redi`, linha 1388): https://t.me/c/2251850114/346037 · https://t.me/c/2251850114/346097 · https://t.me/c/2251850114/346227 · https://t.me/c/2251850114/346126 · https://t.me/c/2251850114/346055

    </details>
* **Trechos inconclusivos / ambíguos / incompletos:**
  * `https://chatgpt.com/?promo_campaig` (`deha`, `Bex` — 15/12): URL truncada no chat `[incompleto no chat]` (provavelmente faltando `n=...`).
  * `https://www.alibabacloud.com/campaig...al_code=A922BY` (`Bekir Arslan` — 14/12): texto exibido truncado no chat (URL completa preservada no link de redirecionamento `r10.net`).
  * `https://one.google.com/about/explore/for-business-` (`Arda` — 15/12): termina com hífen solto `[incompleto no chat]`.
  * Plataforma gratuita com **$800 de saldo** e `GPT Astra 6.3` mencionada por `Ai CenteTr Admin` (15/12 12:33–12:34): não teve nome nem URL revelados no trecho exportado.
  * Clonagem de voz com áudio de 10s (`.wav`/`.mp3`) citada por `Bex` (15/12 07:49–08:01): não especificou o aplicativo/modelo exato.
  * `tempmail.edu.pl` para Gemini Business (`Eta` — 15/12 21:30) e workaround de país sem imposto no Amazon Kiro (`ASPECT` — 14/12 21:38): sem confirmação de resultado no log.
  * Perguntas sem resposta técnica conclusiva: software gratuito de upscaling de vídeo local via GPU (`mustafaa` 14/12 12:21), crack de licença remota (`magnus carlsen` 14/12 13:45), repo para criação automática de contas Google (`Bayram` 15/12 12:24, 13:06), serviço de envio de SMS/aluguel de linha (`H A` 15/12 12:13) e uso de AMD GPU/mining rig para IA local (`yeb` 15/12 12:34).
