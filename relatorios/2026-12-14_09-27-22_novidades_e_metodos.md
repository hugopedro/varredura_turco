# ⚡ Panorama de Novidades, Métodos & IA

> **Arquivo Analisado:** `historico.md` | **Cobertura:** `2026-12-13 13:02:31` a `2026-12-14 09:27:03` | **Linhas/Msgs:** 564 linhas / 561 mensagens | **Idioma Original:** Turco (`tr`) → PT-BR

### 📋 Resumo Executivo & Destaques
* **Antigravity IDE — Risco de Desgaste de SSD & Bans por Proxy:** Relato crítico de que tarefas em background do Antigravity reescrevem logs inteiros (~50 MB → 2–3 GB de escrita por ciclo), motivando a recomendação do [`antigravity-ssd-shield`](https://github.com/F0Rextasy/antigravity-ssd-shield). Em paralelo, contas Google Pro conectadas via **Omniroute** + **OpenCode** sofreram banimento, enquanto **Liftgate** e caminhos oficiais via **ACP/CLI** são apontados como alternativas mais seguras (`🟡 Instável / Exige Workaround`).
* **Ecossistema 3D/CAD com IA (Sculta, OmniBridge MCP & Blender MCP):** Destaque para o repositório em Rust [`sculta`](https://github.com/wrong-nebula/sculta) (alternativa ultraleve de ~3 MB ao Blender voltada a agentes de IA) e o [`omnibridge-mcp`](https://github.com/ayoubmep/omnibridge-mcp) para automação de AutoCAD e desenhos técnicos (`🟢 Ativo / Confirmado`).
* **Novas APIs Gratuitas & Campanhas/Trials (Muitos Bloqueios no SheerID):** Descoberta da base URL `discovery-api.intern-ai.org.cn/v1` oferecendo 50M tokens/semana grátis para GLM e DeepSeek (com alerta de término iminente ou queda para 1M), além de campanhas como **Turkcell AI Plus (6 meses grátis)**, **Gemini for Business (1 mês, 5 seats)** e **Codex for OSS (6 meses)**; em contrapartida, métodos antigos via VPN/documento estudantil estão sendo barrados pelo **SheerID** (`🟡 Instável / Parcial`).
* **Contas ChatGPT K12 & Cortes Severos de Limite na OpenAI:** Venda de contas professor K12 (duração nominal de 18 meses) segue ativa via `store.huiyu-pay.com` (~29 yuan / 257 TL com cupom `smesut`), mas membros relatam cortes drásticos de cota no ChatGPT (`6.2 Sol` consumindo 20% do limite em 1 único prompt de 80k tokens) e instabilidade severa no **Codex** (erro de sobrecarga, 1 sucesso a cada 10 requisições) (`🟡 Instável / Parcial`).
* **Alertas de Consumo de Cota & Qualidade:** **Claude Duet** consome o limite diário de $75 rapidamente e passa a drenar a cota semanal dos demais modelos; no Antigravity, o acesso ao Claude em contas Pro/Estudante foi praticamente zerado (`🔴 Limitado / Degradado`).

### 🗂️ Índice Rápido de Itens Extraídos
| # | Data/Hora | Item / Ferramenta / Método | Categoria | Status | Autor(es) |
|---|-----------|----------------------------|-----------|--------|-----------|
| 1 | 13/12 13:56 | API Gratuita GLM & DeepSeek (50M/sem) + Kilo Gateway + OpenCode | API / Provedor | 🟡 | yeb, Kerelek, Marketing, Toygar |
| 2 | 13/12 14:27 | Antigravity IDE (Bans Proxy/Omniroute, Liftgate, Limite Claude & KDE Wallet) | IDE / Proxy / Risco | 🟡 | İG B4N, Zetsu, Mamii, Çağ Y, Maybe, Tavan Taban |
| 3 | 14/12 08:34 | `antigravity-ssd-shield` & Bug de Escrita em SSD (+ Windows Search) | Ferramenta / Bug | 🟢 | Halil bb, Mamii, deha, Alex |
| 4 | 13/12 13:02 | Codex — Sobrecarga, Falhas 1/10 & Escrita em Disco | Bug / Modelo / CLI | 🔴 | M.Scofield, TRKriptoCanavar, Kerem Erdoğdu, Alex |
| 5 | 13/12 16:27 | Sculta (Blender em Rust 3MB) & Blender MCP | Ferramenta / 3D / MCP | 🟢 | 𝐋𝐚𝐩𝐥𝐚𝐜𝐞, Google Pro Doğrulama, X Y |
| 6 | 13/12 16:30 | OmniBridge MCP (AutoCAD & Desenho Técnico) | MCP / CAD | 🟢 | X Y |
| 7 | 13/12 16:22 | ChatGPT K12 (Contas Professor 18 meses via Huiyu-Pay) | Método / Conta | 🟡 | мєѕυт, Tavan Taban, Zetsu, Serdar, Mamii |
| 8 | 13/12 18:42 | Codex for OSS (6 meses grátis de Astra) | Promoção / Trial | 🟡 | Bex, Mamii, deha |
| 9 | 14/12 02:10 | Gemini for Business (1 mês grátis, 5 seats) | Promoção / Trial | 🟡 | The Samuel |
| 10 | 14/12 08:21 | Turkcell AI Plus (6 meses grátis / 400 GB) | Promoção / Trial | 🟢 | tayz小強, deha, Hunterrock |
| 11 | 14/12 05:15 | ChatGPT Business (`$0` Promo & Cupom 20% off) | Promoção / Trial | 🟡 | Tavan Taban, deha |
| 12 | 13/12 18:58 | Claude Pro Referral (1 semana grátis) & Gestão de Contexto | Trial / Macete | 🟡 | Claude Ref Avcısı, SantanoGana, Nuilas, Kerelek |
| 13 | 14/12 05:47 | MiniApps.ai (`GPT-6 Astra` / `6.3 Astra` grátis) | Site / Provedor | 🟡 | deha, W3bayzes |
| 14 | 14/12 06:35 | FreeAI (Ferramenta gratuita de codificação) | Ferramenta / Site | ❓ | 𝐀𝐊𝐑𝐄𝐏 |
| 15 | 13/12 14:29 | Google AI Pro (VPN EUA / Estudantil) & Bloqueios SheerID (Google/ElevenLabs) | Método / Verificação | 🔴 | Kerem, Hüseyin D., Muhammet, F, Tavan Taban |
| 16 | 13/12 13:56 | OpenCode Rune, Prompt Cache, Mixium, Impeccable & Revisores de Código | Ferramentas / QA | 🟢 | Ai CenteTr Admin, … (via Redi) |
| 17 | 13/12 16:54 | Jailbreak (`lowkeyy`/`lowykey`) para `hy4`, `DeepSeek`, `Muse` & Falha no `6.3 Astra` | Jailbreak / Técnica | 🟡 | ENES, Zetsu, Emre, H A, Volkan Sürme |
| 18 | 13/12 18:16 | Bypass de Tethering Ilimitado via TTL (`netsh`) & Alternativa ao PdaNet+ | Rede / Bypass | 🟡 | mustafaa, Zetsu, Google Pro Doğrulama |
| 19 | 14/12 05:17 | Poyraz Hosting VDS (Cupons `R10` 50% / `YUZDE25` 25%) | Infra / Desconto | 🟢 | мєѕυт |
| 20 | 13/12 14:08 | Temp Mail (>100 inboxes/dia p/ GitHub) vs Mailtrap & Scraping Limits | Infra / Scraping | 🟡 | Kerelek Lele, 𝒮𝓎𝓈, Volkan Sürme |

---

## 🔴 Novidades Mais Importantes & Métodos Principais

### 1. [13/12] API Gratuita Semanal de 50M Tokens (GLM & DeepSeek) e Alternativas Free
> **Autor(es):** yeb (13/12 13:56, via resumo Redi — [ref](https://t.me/c/2251850114/343833)), Kerelek Lele (13/12 13:56–14:03, refs [343824](https://t.me/c/2251850114/343824), [343828](https://t.me/c/2251850114/343828), [344323](https://t.me/c/2251850114/344323)), Marketing (13/12 13:58–14:00, ref [344304](https://t.me/c/2251850114/344304)), Toygar (13/12 14:03–14:04) | **Link/Repo:** `discovery-api.intern-ai.org.cn/v1` | **Status:** 🟡 Instável / Parcial / Em Transição | **Endpoint/Plataforma:** `discovery-api.intern-ai.org.cn/v1` / Kilo Gateway / OpenCode

* **Contexto & Funcionamento:**
  * Compartilhada uma API gratuita que entrega **50 milhões de tokens semanais** para modelos **GLM** e **DeepSeek** via endpoint compatível `discovery-api.intern-ai.org.cn/v1` (em `13/12 13:58`, Marketing repostou o endereço com um erro de digitação contendo espaço: `discovery-api.intern-ai.org. cn/v1`).
  * No mesmo resumo Redi (`13/12 13:56`), Kerelek apontou que o **Kilo Gateway** também oferece modelos gratuitos, mas esclareceu que não existe DeepSeek totalmente gratuito e ilimitado.
* **Passo a Passo / Uso Citado:**
  * Configurar a `base URL` como `discovery-api.intern-ai.org.cn/v1`.
  * Kerelek Lele (`13/12 14:02`) sugeriu abrir e conectar de 5 a 10 contas como reserva (*yedek*).
* **Parâmetros, Modelos, Limites & Requisitos:**
  * Modelos: **GLM** e **DeepSeek**.
  * Cota informada: **50M tokens/semana** por conta.
* **Observações, Workarounds & Contrapontos do Chat:**
  * Kerelek Lele (`13/12 14:03`) alertou que a oferta gratuita direta terminaria no dia seguinte (`14/12`), mas afirmou que o **OpenCode** (`opencode`) continuava fornecendo acesso gratuito.
  * Toygar (`13/12 14:03–14:04`) citou `subq savant` e comentou que o plano gratuito estaria caindo para **1M** (`free 1m a düşüyo galiba`).

---

### 2. [13/12–14/12] Antigravity IDE: Risco de Banimento por Proxy/Omniroute, Liftgate & Queda de Limites Claude
> **Autor(es):** Bayram (13/12 13:56, via Redi [343922](https://t.me/c/2251850114/343922)), İG B4N Online Bysmartien (13/12 14:27–15:00), Google Pro Doğrulama (13/12 15:12–15:23), Mamii (13/12 14:57–15:28, 19:09), ENES (13/12 15:26–15:29, refs [344419](https://t.me/c/2251850114/344419), [344424](https://t.me/c/2251850114/344424), [344428](https://t.me/c/2251850114/344428)), Zetsu (13/12 13:51, 14:28, 15:27), Tavan Taban (13/12 16:15–16:17), Maybe (13/12 19:52), Ça Y (14/12 02:20, 03:49), Pantear (14/12 02:38) | **Link/Repo:** `Não informado` | **Status:** 🟡 Instável / Parcial / Exige Workaround | **Endpoint/Plataforma:** Antigravity (`Agy`), Liftgate, Omniroute, OpenCode, OpenCodex, 9Router, Cliproxyapi

* **Contexto & Funcionamento:**
  * **Limites do Claude no Antigravity:** Usuários confirmaram que assinaturas Google AI Pro (especialmente estudantis/método) praticamente não liberam mais cota para modelos Claude no Antigravity. İG B4N Online Bysmartien relatou ter visto limite de 100 em apenas 1 conta AI Pro, que se esgotou após 2 mensagens diárias/semanais. Zetsu explicou que mesmo no plano **Ultra** o Claude é apenas "de fachada" (*göstermelik*) devido ao investimento do Google na Anthropic.
  * **Proxies, Routers & Risco de Banimento:** Há divisão clara entre ferramentas seguras e ferramentas que disparam banimentos nas contas Google Pro:
    * **Omniroute + OpenCode:** Ça Y (`14/12 03:49`) confirmou ter tido sua conta Pro **banida** após conectar ao **Omniroute** e **OpenCode** (sem passar direto pelo Antigravity) e perguntou se recursos/apelações costumam reabrir a conta (sem confirmação de desbloqueio).
    * **OpenCodex:** Google Pro Doğrulama (`13/12 15:13`) suspeita que o `opencodex` causa banimento; Mamii (`13/12 15:13`) relatou ainda que o `opencodex` possui bug na `context window` (*content window*), corrigido manualmente pelo agente de IA.
    * **Cliproxyapi:** Bayram (via Redi `343922`) afirmou que é seguro (não rouba contas), mas os serviços podem aplicar ban.
    * **Liftgate (Recomendado pelo chat):** Mamii (`13/12 15:20`, `19:09`) recomendou conectar as contas ao **Liftgate** e, a partir dele, ligar a qualquer cliente/Codex sem tomar ban. F (`13/12 16:15`) e X Y (`16:15`) explicaram que o Liftgate funciona em esquema *round-robin* (ao esgotar uma conta, passa para a seguinte).
    * **ACP / CLI:** Ao ser perguntado por Kerelek Lele (`13/12 19:07`) se fazer proxy no Antigravity baniria a conta, Maybe (`13/12 19:52`) respondeu: *"Podem te banir (`Yok edebilirler`), em vez disso use o caminho via **ACP** ou **CLI**"*.
* **Passo a Passo / Troca de Contas Citada:**
  * Para múltiplas contas no Linux, Tavan Taban (`13/12 16:15`) usa **KDE Wallet** para alternar diretamente entre 5–6 contas sem problemas há quase 1 mês (Zetsu também opera 6 contas).
* **Observações, Workarounds & Contrapontos do Chat:**
  * Pantear (`14/12 02:38`) perguntou se múltiplas assinaturas estudantis no mesmo dispositivo via Antigravity causam ban (sem resposta direta após a pergunta).
  * ENES (`13/12 15:26–15:29`) elogiou a nova UI/UX do Antigravity, mas reclamou de lentidão extrema (*aşırı yavaşlık*) no momento. Kerem Erdoğdu (`13/12 15:34`) criticou tanto Antigravity quanto Codex, dizendo que gostou dos modelos Gemini, mas achou o Codex ainda pior por não manter comunicação entre mensagens no harness.

---

### 3. [14/12] Bug Crítico de Escrita em SSD no Antigravity (`antigravity-ssd-shield`) & Windows Search
> **Autor(es):** Halil bb (14/12 08:34, 08:43–08:44, 09:27), deha (14/12 08:43–08:44), Mamii (14/12 08:44–08:48), Alex (14/12 09:11) | **Link/Repo:** https://github.com/F0Rextasy/antigravity-ssd-shield | **Status:** 🟢 Ativo / Confirmado | **Endpoint/Plataforma:** Antigravity IDE / MCP / Windows

* **Contexto & Funcionamento:**
  * Halil bb alertou que as *tasks* em segundo plano do Antigravity desgastam gravemente o SSD: em vez de anexar uma linha no final de um arquivo de log de ~50 MB, a aplicação reescreve o arquivo inteiro do zero a cada atualização, gerando **2 a 3 GB de escrita contínua** em sessões longas.
  * Alex (`14/12 09:11`) confirmou o problema no Antigravity e afirmou que o **Codex** se mostrou ainda pior nesse aspecto, exigindo intervenção manual.
  * Mamii (`14/12 08:44`) acrescentou que o serviço **Windows Search** chega a escrever/apagar **2 TB por dia** em alguns cenários.
* **Passo a Passo / Instalação / Configuração:**
  <details>
  <summary>Mitigações compartilhadas no chat (MCP Shield + Desativação do Windows Search)</summary>

  1. **Antigravity SSD Shield:** Instalar/conectar via MCP o repositório oficial compartilhado por Halil bb (`14/12 08:34`):
     ```text
     https://github.com/F0Rextasy/antigravity-ssd-shield
     ```
     *(Halil bb recomenda enviar o link diretamente ao agente de IA para que ele configure o MCP e analise os logs locais).*
  2. **Desativar Windows Search (Windows — por Mamii, 14/12 08:46–08:47):**
     - Pressione `Win + R` e digite `services.msc`.
     - Selecione qualquer item, pressione `W` e localize **Windows Search**.
     - Clique com o botão direito → **Propriedades** → **Tipo de inicialização:** `Desativado`.
     - Clique com o botão direito novamente → **Parar** (*Durdur*).

  </details>
* **Observações & Contrapontos:**
  * deha (`14/12 08:43–08:44`) comentou limpar semanalmente as pastas dos agentes ("*memory killers*") e relatou já ter encontrado incontáveis processos `cmd` abertos em background por uma conexão MCP.

---

### 4. [13/12–14/12] Ecossistema 3D & CAD para Agentes de IA: `Sculta`, `OmniBridge MCP` & `Blender MCP`
> **Autor(es):** 𝐋𝐚𝐩𝐥𝐚𝐜𝐞 (13/12 16:27–16:29, refs Redi [344512](https://t.me/c/2251850114/344512), [344518](https://t.me/c/2251850114/344518)), X Y (13/12 16:24–16:36, refs [344480](https://t.me/c/2251850114/344480), [344543](https://t.me/c/2251850114/344543)), Google Pro Doğrulama (13/12 16:25–16:29, refs [344492](https://t.me/c/2251850114/344492), [344525](https://t.me/c/2251850114/344525)), Alex (13/12 17:42), Mamii (13/12 16:23, 16:29) | **Link/Repo:** https://github.com/wrong-nebula/sculta e https://github.com/ayoubmep/omnibridge-mcp | **Status:** 🟢 Ativo / Confirmado | **Endpoint/Plataforma:** Rust / Blender / AutoCAD / MCP

* **Contexto & Funcionamento:**
  * **Sculta (`wrong-nebula/sculta`):** Ferramenta 3D escrita em **Rust**, com apenas **~3 MB** (*aşırı lightweight*), concebida como um "Blender para agentes de IA", muito mais rápida que o Blender tradicional. 𝐋𝐚𝐩𝐥𝐚𝐜𝐞 conectou o **Blender MCP** ao Sculta.
  * **OmniBridge MCP (`ayoubmep/omnibridge-mcp`):** Compartilhado por X Y (`13/12 16:35`), conecta **AutoCAD** e outros softwares de desenho/3D automaticamente. Recebe instruções com medidas em graus e radianos e executa projetos técnicos completos, sendo considerado por X Y muito superior aos *gates* nativos em velocidade e qualidade.
  * **Blender MCP vs Python direto:** Google Pro Doğrulama (`13/12 16:29`) observou que o Blender MCP basicamente gera um arquivo `.py` e o executa dentro do Blender — o que também pode ser feito sem MCP pedindo o script Python diretamente ao modelo.
* **Parâmetros, Modelos & Resultados Relatados:**
  * **Astra 6.3** (via gate + Blender) e **Neon xhigh** (no Antigravity + Blender MCP) geraram malhas 3D completas (*full mesh / full poly*), mapas estilo GTA 5 e jogos completos estilo NFS com prompts curtos (X Y, Google Pro Doğrulama e Alex). Mamii contrapôs inicialmente citando **Tripo** como solução dedicada para 3D.

---

### 5. [13/12–14/12] Métodos de Assinatura, Contas K12 & Promoções de Acesso
> **Autor(es):** мєѕυт, Tavan Taban, Zetsu, Serdar, Pastalikek, tayz小強, Bex, The Samuel, deha, Hunterrock, Claude Ref Avcısı, Kerem, Hüseyin D., F, Muhammet | **Status:** 🟡 Misto (Ativos e Bloqueados)

#### 5.1. ChatGPT K12 (Contas Professor — 18 meses)
* **Link:** https://store.huiyu-pay.com/?group=codex-k12 (мєѕυт, `14/12 03:47`)
* **Preço & Cupom:** 39 yuan (~299 TL); com o código promocional **`smesut`** cai para **29 yuan (~257 TL)**. Zetsu (`14/12 04:52–04:57`) e Serdar (`14/12 06:04`) confirmaram compra bem-sucedida usando **Stripe** com cartão turco.
* **Validade & Riscos:** Prazo oficial de **18 meses** (não é mensal), mas sem garantia contra quedas (*patlama*). мєѕυт e Tavan Taban relatam uso há ~3 meses sem queda; Pastalikek e tayz小強 (`14/12 08:36–08:37`) confirmam que suas contas K12 seguem ativas com acesso ao **Astra 6.3**.
* **Contraponto:** Mamii (`13/12 16:23`) alerta: *"Não comprem GPT, muito menos +K12"*, e Ss (`13/12 17:17`) mencionou aumento recente de preço pelo vendedor.

#### 5.2. Turkcell — 6 Meses Grátis de Google AI Plus (400 GB)
* **Autor(es):** tayz小強 (`14/12 08:21–08:36`), deha (`08:31–08:33`), Hunterrock (`08:35–08:36`) | **Status:** 🟢 Ativo / Confirmado
* **Regras & Cuidados:** Dá 6 meses grátis de AI Plus (com 400 GB) para clientes Turkcell. **Hunterrock** recomenda fortemente **não resgatar no e-mail pessoal**: o plano Plus tem limites muito baixos (apenas 1 modelo), pode colocar a conta em um *pool* limitado durante picos e impedir resgates de campanhas melhores no futuro. Recomenda criar e-mails reservas (*yedek mail*) e compartilhar limites via **Grupo Familiar** (*aile*). tayz小強 relatou que sua conta virou conta familiar automaticamente (possivelmente por a linha móvel estar no nome do pai).

#### 5.3. Codex for OSS (6 Meses Grátis de Astra)
* **Autor(es):** Bex (`13/12 18:42`, refs Redi [344600](https://t.me/c/2251850114/344600), [344601](https://t.me/c/2251850114/344601)), Mamii & deha (`18:44–18:45`) | **Link:** https://openai.com/tr-TR/form/codex-for-oss/ | **Status:** 🟡 Exige Requisitos Rígidos
* **Observação:** Exige comprovação rigorosa de projeto open-source relevante; Mamii e deha alertaram que não é gratuito irrestrito ("quem tem um projeto nesse nível já pega **Claude Startup**").

#### 5.4. Gemini for Business (1 Mês Grátis — 5 Seats)
* **Autor(es):** The Samuel (`14/12 02:10`, ref Redi [30649/344718](https://t.me/c/2251850114/30649/344718)) | **Status:** 🟡 Requer Domínio Próprio
* **Links:** https://one.google.com/about/explore/for-business- `[incompleto no chat]` e https://gemini.google/business/
* **Requisito:** Exige e-mail com domínio próprio (*need mail domain*).

#### 5.5. ChatGPT Business — Promo `$0` (5 Usuários) & Cupom 20% Off
* **Autor(es):** Tavan Taban (`14/12 05:15`) & deha (`14/12 05:41–05:42`) | **Status:** 🟡 Parcial / Dependente de Elegibilidade
* **Cupom 20% off:** Post no X com códigos de 20% de desconto: https://x.com/zhuxufng154415/status/2132386468568211737?a=OC0pStUhD6Adj1KVaYQ&s=46
* **Promo `$0`:** Link compartilhado por deha: https://chatgpt.com/?promo_campaig `[incompleto no chat]` (também citado como `chatgpt.com/?promo_campaig…`). Passos: usar conta nova/elegível → selecionar plano **Business** (até 5 usuários) → confirmar valor hoje `$0` na tela de pagamento → adicionar cartão. Não funcionou para deha, mas funcionou para outros usuários conforme relato citado.

#### 5.6. Bloqueios SheerID (Google AI Pro 12m & ElevenLabs 3m) e Gemini CLI
* **Google AI Pro (VPN EUA / Estudantil):** Muhammet e Tavan Taban (`13/12 14:29–14:30`) relataram que o método de pegar Pro em Gmails novos (e 1 mês grátis de GPT Plus) foi patchado (*fixlemişler galiba*). Kerem (`13/12 18:25`) mencionou que VPN dos EUA daria 12 meses de Google Pro, mas Hüseyin D. (`18:26–18:31`) confirmou que o **SheerID** bloqueia antes mesmo de abrir o upload de documento estudantil (*"sen olduğunu doğrulayamadık"*). Mamii (`18:26`) alertou ainda que essa variante pode não trazer o modelo **Neon Carbon**. Quanto a contas já verificadas anteriormente com documento estudantil falso, Tavan Taban (`13/12 16:06`) e Google Pro Doğrulama (`16:19`) avaliam baixo risco de banimento imediato porque checagem com universidades turcas esbarraria na lei **KVKK**.
* **ElevenLabs (3 meses grátis):** F (`13/12 14:47–14:50`) tentou o método compartilhado no grupo, mas também foi bloqueado pelo **SheerID**.
* **Gemini CLI:** Ahmet (`14/12 02:42`) e Ai CenteTr Admin (`03:13`, ref Redi [344727](https://t.me/c/2251850114/344727)) confirmaram que **não funciona** com assinatura estudantil (`🔴 Não suportado`).

---

## 🟢 Ferramentas Menores, Recursos, BINs & Macetes Práticos

### 🔗 Repositórios, Sites, Proxies & Serviços Gratuitos
| # | Nome / Domínio | URL | Finalidade | Observações / Status | Autor |
|---|----------------|-----|------------|----------------------|-------|
| 1 | `antigravity-ssd-shield` | https://github.com/F0Rextasy/antigravity-ssd-shield | Proteção contra reescrita massiva de logs em SSD pelo Antigravity | 🟢 Conectável via MCP | Halil bb |
| 2 | `sculta` | https://github.com/wrong-nebula/sculta | Software 3D estilo Blender em Rust (~3 MB) para agentes de IA | 🟢 Testado com Blender MCP | 𝐋𝐚𝐩𝐥𝐚𝐜𝐞 |
| 3 | `omnibridge-mcp` | https://github.com/ayoubmep/omnibridge-mcp | MCP para conectar AutoCAD e outros softwares técnicos | 🟢 Converte graus/radianos | X Y |
| 4 | Intern-AI Discovery API | `discovery-api.intern-ai.org.cn/v1` | Endpoint compatível com 50M tokens/semana grátis (GLM / DeepSeek) | 🟡 Pode cair para 1M / expirar 14/12 | yeb (Redi), Marketing, Kerelek, Toygar |
| 5 | `miniapps.ai` | https://miniapps.ai/tr/gpt-6-astra | Acesso web gratuito a GPT-6 Astra e 6.3 Astra | 🟡 Limite grátis acabou em 2 prompts (`6.3`) | deha (refs [344792](https://t.me/c/2251850114/344792), [344798](https://t.me/c/2251850114/344798)) |
| 6 | `freeai.com` | https://www.freeai.com/download | Ferramenta gratuita e ilimitada de codificação vista no X | ❓ Não testada por membros | 𝐀𝐊𝐑𝐄𝐏 (ref [30649/344808](https://t.me/c/2251850114/30649/344808)) |
| 7 | `openai.com` (OSS) | https://openai.com/tr-TR/form/codex-for-oss/ | Formulário de 6 meses grátis de Astra/Codex para projetos OSS | 🟡 Exige critérios rígidos | Bex (refs [344600](https://t.me/c/2251850114/344600), [344601](https://t.me/c/2251850114/344601)) |
| 8 | `gemini.google` / `one.google` | https://gemini.google/business/ \| https://one.google.com/about/explore/for-business- `[incompleto no chat]` | 1 mês grátis Gemini for Business (5 seats) | 🟡 Requer e-mail com domínio | The Samuel (ref [30649/344718](https://t.me/c/2251850114/30649/344718)) |
| 9 | `store.huiyu-pay.com` | https://store.huiyu-pay.com/?group=codex-k12 | Loja de contas ChatGPT K12 (18 meses) | 🟡 29 yuan (257 TL) c/ cupom `smesut` via Stripe | мєѕυт, Zetsu, Serdar |
| 10 | `x.com` (Cupom Business) | https://x.com/zhuxufng154415/status/2132386468568211737?a=OC0pStUhD6Adj1KVaYQ&s=46 | Códigos de 20% de desconto para ChatGPT Business | ❓ Compartilhado sem teste local | Tavan Taban |
| 11 | `chatgpt.com` (Promo) | https://chatgpt.com/?promo_campaig `[incompleto no chat]` | Link promocional Business `$0` (até 5 usuários) | 🟡 Falhou para deha; requer elegibilidade | deha |
| 12 | `claude.ai` (Referral) | https://claude.ai/referral/iI6Kd43sZw | Convite de 1 semana grátis do Claude Pro | 🔴 Expiração em minutos (usado por SantanoGana/Nuilas) | Claude Ref Avcısı |
| 13 | `poyrazhosting.com.tr` | https://www.poyrazhosting.com.tr/vds_sunucu.php | VDS/VPS com cupons `R10` (50% semestral) e `YUZDE25` (25% anual) | 🟢 Promoção ativa | мєѕυт |
| 14 | `vt.tiktok.com` | https://vt.tiktok.com/ZSGSboXNA/ | Vídeo sobre fluxo/uso de Git | 🟢 Informativo | yeb |

### 💳 BINs, Trials & Promoções Compartilhadas
> [!NOTE]
> **Nenhuma BIN de cartão de crédito foi reportada no período.** A ocorrência de *"Bin liraya zaten bir iki milyar token ediyor neredeyse"* (Kerelek Lele, `13/12 13:38`) refere-se ao numeral turco **`bin` = 1.000** ("por 1.000 liras turcas"), não a um prefixo BIN bancário.

| # | Serviço / Plataforma | Tipo / Benefício | Requisitos / Cupons | Status / Relatos | Autor |
|---|----------------------|------------------|---------------------|------------------|-------|
| 1 | **Turkcell + Google AI Plus** | 6 meses grátis (400 GB) | Linha Turkcell | 🟢 Ativo; evitar conta pessoal e usar Grupo Familiar | tayz小強, Hunterrock |
| 2 | **Claude Pro Referral** | 1 semana grátis (até 21/12) | Cartão virtual (*sanal kart*) rápido no checkout | 🟡 Bot `Claude Ref Avcısı` marca ativos da última 1h; cobra se demorar | Claude Ref Avcısı, SantanoGana, Nuilas |
| 3 | **ChatGPT K12** | Conta professor 18 meses | 29 yuan (~257 TL) via Stripe + cupom `smesut` | 🟡 Risco de queda; relatos de 3+ meses estáveis | мєѕυт, Zetsu, Pastalikek |
| 4 | **Gemini for Business** | 1 mês grátis (5 seats) | E-mail com domínio próprio | 🟡 Requer domínio corporativo | The Samuel |
| 5 | **Codex for OSS** | 6 meses grátis Astra | Projeto Open Source elegível | 🟡 Critérios rígidos | Bex, Mamii |
| 6 | **ChatGPT Business Promo** | `$0` hoje (até 5 seats) ou 20% off | Conta elegível + cartão | 🟡 Não funcionou para deha | deha, Tavan Taban |
| 7 | **Poyraz Hosting VDS** | 50% (6m) / 25% (12m) | Cupons `R10` e `YUZDE25` | 🟢 Divulgado em 14/12 | мєѕυт |
| 8 | **Papara** | Cashback contínuo | Conta Papara | 🟢 Mencionado como boa oportunidade | SAMUELVANUNU |

### 🤖 Modelos, Provedores, Routers & Economia de Cota
* **Mapeamento de Modelos & Codinomes Citados:**
  * **Ecossistema OpenAI / ChatGPT:**
    * **`Astra` / `6.3 Astra` / `GPT-6 Astra` / `Astra Ultra`:** Elogiado em design, geração 3D via Blender (mapas GTA 5, jogos Spider-Man/NFS) e código. **Contraponto de cota:** Emre (via Redi [343985](https://t.me/c/2251850114/343985), [344027](https://t.me/c/2251850114/344027), [344103](https://t.me/c/2251850114/344103)) relatou que `6.3 Astra` (junto ao `Fable`) "bebe" tokens vorazmente; já **vladist ➟** (via Redi [344067](https://t.me/c/2251850114/344067)) usou `Astra Ultra` por 3 horas gastando apenas **2% da cota**.
    * **`6.2 Sol`:** Modelo mais barato ($1), porém Alexander Mahone (`14/12 06:07–06:13`, refs [344801](https://t.me/c/2251850114/344801), [344806](https://t.me/c/2251850114/344806)) alertou que 1 único prompt de 80k tokens consumiu **20% da cota**.
    * **`Tierra` / `Terra` & `Luna`:** X Y (`13/12 16:26`) citou `Luna`, `Sol`, `Astra` e recomendou evitar `Tierra`/`Terra`.
    * **`Fable` / `Fable 5`:** Citado por consumo altíssimo de tokens (Emre) e como referência de nível comparável a `Neon medium`/`high` (X Y).
  * **Ecossistema Google / Gemini:**
    * **`Neon` (`medium` / `high` / `xhigh`):** Zetsu (`13/12 13:53`, refs [344283](https://t.me/c/2251850114/344283), [344293](https://t.me/c/2251850114/344293)) considera `Neon` equivalente ao `Opus` (encontrou 21 vulnerabilidades/falhas em código gerado pelo Claude); Tavan Taban (`14/12 09:18`) elege `Neon xhigh` como melhor modelo em orquestração (esgota limite semanal, mas não o de 5 horas).
    * **`Carbon` / `Neon Carbon` / `Menekşe`:** W3bayzes (`14/12 09:07–09:08`) elogiou `Carbon` ("menekşe"); Halil bb (`09:12`) reclamou que consome cota rápido demais. Citado também como possível ausência no plano VPN EUA 12 meses (Mamii) ou pacote de 180 TL (SAMUELVANUNU).
    * **`Dot`:** tayz小強 (`14/12 08:37`) considerou excelente em qualidade, porém com raciocínio muito lento.
  * **Ecossistema Anthropic / Claude:**
    * **`Opus` (`5.5` / `5.6`):** Referência de desempenho comparada ao `Neon`.
    * **`Claude Duet`:** Alex (`14/12 04:50`) alertou para **não usar** em tarefas longas em background: esgota o limite diário de **$75** rapidamente e passa a consumir a cota semanal dos demais modelos (confirmado por ettfcs `13/12 19:20` e Nuilas `19:32`).
  * **Outros Modelos & Ferramentas:**
    * **`Muse Ember 1.1`:** W3bayzes (via Redi [343963](https://t.me/c/2251850114/343963), [344031](https://t.me/c/2251850114/344031)) avaliou bem como modelo gratuito rápido para código (via `OpenCode Go`, citado como ilimitado). Em `14/12 03:13`, Ai CenteTr Admin relatou instabilidade no `Muse`.
    * **`hy4` & `DeepSeek 4.1`:** Citados em testes de jailbreak.
    * **OpenCode Rune:** Novo frontend desktop do OpenCode usando mesmos agentes/modelos, em estágio inicial de desenvolvimento (via Redi [343769](https://t.me/c/2251850114/343769)).
    * **OpenCode Prompt Cache:** Configurar chave no OpenCode ativa *prompt cache* e reduz consumo (Ai CenteTr Admin, via Redi [344137](https://t.me/c/2251850114/344137)).
    * **Mixium & Impeccable:** Mixium citado como gratuito com infraestrutura avançada sem exigir *skills* (Ai CenteTr Admin, refs [344135](https://t.me/c/2251850114/344135), [344144](https://t.me/c/2251850114/344144)); Impeccable usado para frontend (ref [344142](https://t.me/c/2251850114/344142)).
    * **Ferramentas de Code Review / QA:** **CodeRabbit** (PR e *edge cases*), **Greptile** (análise de projeto), **Metabob** (erros de lógica) e **Bugpatrol** (alternativa open-source) — Ai CenteTr Admin (ref [344146](https://t.me/c/2251850114/344146)).
    * **Economia de Cota & Confiabilidade:** Kerelek (ref [343880](https://t.me/c/2251850114/343880)) recomenda comprimir o contexto para a memória ou resumir e transferir para um novo chat no Claude. Zetsu (`13/12 13:50, 14:16`) e Kerem Erdoğdu (`14:14`) recomendam validação cruzada ("duplo olhar" entre modelos) e testes de regressão reais sem *mocks*.
    * **Outros serviços citados:** **Google Flow + Google MCP / Higgsfield** (1.500 créditos — F `13/12 16:11`), **Mailtrap** vs serviço de **Temp Mail** (>100 inboxes/dia compatível com GitHub — Kerelek Lele & 𝒮𝓎𝓈 `13/12 14:08–14:11`), **ChatGPT Sites** (plugin citado por Aybars `13/12 20:04`), **Agy Automations** (Jasberr `13/12 20:07`), **Amazon SES** (İG B4N `13/12 16:16`) e **AWS** com créditos para subir instância temporária de modelo *uncensored* (B. `13/12 16:52`).

### 🧩 Configs, Scripts, Prompts & Schemas Vazados
> [!NOTE]
> Nenhum arquivo `config.json`, `.toml`, `.env`, schema JSON completo ou texto literal de *system prompt* / *jailbreak* foi colado diretamente neste recorte do chat (Bayram prometeu em `13/12 15:16` publicar um prompt e guia de uso no dia seguinte). Abaixo estão os **comandos, parâmetros técnicos e configurações operacionais** transcritos do log:

1. **Bypass de Tethering / Internet Móvel Ilimitada via TTL (Windows CMD):**
   - **Autor:** Google Pro Doğrulama (`13/12 18:57`) | **Alternativa citada:** `PdaNet+` (mustafaa relatou quedas no Wi-Fi; o comando abaixo não alterou o valor no teste dele em `19:05`, mas Zetsu em `18:36–18:46` reforçou ser o método mais garantido se configurado corretamente).
   ```cmd
   netsh int ipv4 set glob defaultcurhoplimit=65
   ```
2. **Parâmetros de Scraping / Rate-Limit para Sites sem API Oficial:**
   - **Autor:** Volkan Sürme (`13/12 19:02`) — especificações técnicas para coleta HTML sem API oficial:
     - Método: HTML scraping (parser sujeito a quebra se o DOM mudar); *challenge* manual.
     - Orçamento padrão: **60 minutos / 150 requisições**.
     - Cooldown após HTTP `429`: **15 minutos**.
     - Intervalo mínimo entre requisições: **0.45 s** (aumentado dinamicamente ao atingir limite).
3. **Configuração de Jailbreak (`lowkeyy` / `lowykey`) por Modelo:**
   - **Autor(es):** ENES (`13/12 16:56`, ref Redi [344554](https://t.me/c/2251850114/344554)) e Zetsu (`14/12 03:44`, ref Redi [344736](https://t.me/c/2251850114/344736)).
   - `hy4`: aceita jailbreak com facilidade.
   - `DeepSeek`: definir modo de pensamento (*thinking mode*) em **`orta` (médio)** — em `high` recusa com mais frequência.
   - `Muse`: o prompt `lowykey` (da seção *jailbreak* do grupo) funciona bem.
   - `6.3 Astra`: prompt de jailbreak anterior do grupo **falhou** para Emre (`13/12 14:36`, manipulação de cookies) e H A (`14/12 04:25`).

---

## ⚠️ Alertas do Período, Segurança & Bugs

> [!WARNING]
> **Aumentos de Preço, Quedas de Cota & Downgrades:**
> * **ChatGPT / OpenAI (`6.2 Sol` & Contas):** Alexander Mahone (`14/12 06:07–06:13`, refs [344801](https://t.me/c/2251850114/344801), [344806](https://t.me/c/2251850114/344806)) e deha (`14/12 06:11`) relataram queda acentuada de limites: 10 contas perderam cota e um único prompt de 80k tokens no `6.2 Sol` consumiu 20% do limite.
> * **Claude Duet & Antigravity:** Limite diário de `$75` no `Claude Duet` esgota rápido e drena a cota semanal de outros modelos (Alex `14/12 04:50`, ettfcs `13/12 19:20`). No Antigravity, o limite de Claude em contas Pro/Estudante foi praticamente zerado (İG B4N `13/12 14:27`, Zetsu `14:28`).
> * **K12 & APIs Gratuitas:** Preço do K12 sofreu reajuste segundo Ss (`13/12 17:17`); oferta gratuita da API `discovery-api.intern-ai.org.cn/v1` prevista para encerrar em `14/12` ou cair para 1M (Kerelek Lele & Toygar `13/12 14:03–14:04`).
> * **Campanhas Turkcell AI Plus:** Hunterrock (`14/12 08:35`) alerta que limites promocionais são baixos e podem sofrer redução unilateral ou jogar a conta pessoal em *pool* restrito.

> [!CAUTION]
> **Riscos de Banimento, Detecção & Segurança:**
> * **Banimento por Omniroute + OpenCode:** Ça Y (`14/12 03:49`) teve sua conta Google Pro **banida** após vinculá-la ao **Omniroute** e **OpenCode**. Maybe (`13/12 19:52`) e Google Pro Doğrulama (`13/12 15:13`) alertaram contra proxying direto no Antigravity e uso do **OpenCodex**, recomendando **ACP/CLI** ou **Liftgate**.
> * **SheerID Anti-Fraude:** Verificação bloqueando método VPN EUA de 12 meses do Google AI Pro e 3 meses do ElevenLabs antes mesmo do upload de documento (Hüseyin D. `13/12 18:26–18:31`, F `14:47–14:50`).
> * **Cobrança Indevida no Referral Claude Pro:** O bot `Claude Ref Avcısı` (`13/12 18:58`) alerta que atrasar na tela de pagamento cancela o trial gratuito de 1 semana e tenta cobrar o cartão — recomenda-se usar **cartão virtual** (*sanal kart*).
> * **Ferramenta Não Auditada (`FreeAI`) & Contas K12:** `freeai.com/download` (𝐀𝐊𝐑𝐄𝐏 `14/12 06:35`) não foi testado pelos membros; contas K12 podem cair a qualquer momento (*patlama riski*, мєѕυт `14/12 04:43`).

> [!IMPORTANT]
> **Bugs, Consumo Anômalo & Comportamento dos Modelos:**
> * **Desgaste de SSD (Antigravity, Codex & Windows Search):** Antigravity reescreve logs inteiros de ~50 MB gerando 2–3 GB por atualização (Halil bb `14/12 08:43`); Codex apresentou comportamento ainda pior (Alex `14/12 09:11`); Windows Search chega a 2 TB/dia de leitura/escrita (Mamii `14/12 08:44`); conexões MCP podem gerar múltiplos processos `cmd` zumbis (deha `14/12 08:44`).
> * **Codex Indisponível:** Erro `"Our servers are currently overloaded. Please try again later."` com apenas 1 em cada 10 requisições respondidas (M.Scofield `13/12 13:02`, ref Redi [344249](https://t.me/c/2251850114/344249), [344253](https://t.me/c/2251850114/344253)) e falha de comunicação entre mensagens no harness (Kerem Erdoğdu `13/12 15:34`).
> * **Bug na Context Window do OpenCodex:** Relatado por Mamii (`13/12 15:13`), exigindo correção pelo agente de IA.
> * **Omissões do Gemini & Queda Meta/Muse:** Google Pro Doğrulama (`13/12 13:47`, refs [343960](https://t.me/c/2251850114/343960), [344278](https://t.me/c/2251850114/344278), [344281](https://t.me/c/2251850114/344281)) e ettfcs (`14:26`) apontam que Gemini frequentemente entrega trabalho incompleto até ser explicitamente auditado; Crm Developer (`14/12 02:13`) reportou queda geral de serviços da **Meta**; Ai CenteTr Admin (`14/12 03:13`) notou falha no **Muse**.

---

## 🔍 Auditoria de Cobertura (Anti-Omissão)
* **Total de URLs/endpoints únicos detectados no log:** 64 (sendo 14 URLs externas `https://`, 1 endpoint sem esquema `discovery-api.intern-ai.org.cn/v1` — também grafado com espaço acidental `discovery-api.intern-ai.org. cn/v1` — e 49 links internos de referência de mensagens nos resumos do bot `Redi`). — **Incluídas no relatório:** 64 (100% de cobertura).
  <details>
  <summary>Lista completa das 49 referências dos digests do bot Redi verificadas no log</summary>

  * Bloco Redi `13/12 13:56` (L44): `https://t.me/c/2251850114/343833`, `https://t.me/c/2251850114/343824`, `https://t.me/c/2251850114/343828`, `https://t.me/c/2251850114/343985`, `https://t.me/c/2251850114/344027`, `https://t.me/c/2251850114/344103`, `https://t.me/c/2251850114/344067`, `https://t.me/c/2251850114/343960`, `https://t.me/c/2251850114/344278`, `https://t.me/c/2251850114/344281`, `https://t.me/c/2251850114/343963`, `https://t.me/c/2251850114/344031`, `https://t.me/c/2251850114/343922`, `https://t.me/c/2251850114/343769`, `https://t.me/c/2251850114/344137`, `https://t.me/c/2251850114/344135`, `https://t.me/c/2251850114/344144`, `https://t.me/c/2251850114/344142`, `https://t.me/c/2251850114/344146`, `https://t.me/c/2251850114/343880`, `https://t.me/c/2251850114/344249`, `https://t.me/c/2251850114/344253`, `https://t.me/c/2251850114/344283`, `https://t.me/c/2251850114/344293`.
  * Bloco Redi `14/12 08:38` (L525): `https://t.me/c/2251850114/344304`, `https://t.me/c/2251850114/344323`, `https://t.me/c/2251850114/344356`, `https://t.me/c/2251850114/344357`, `https://t.me/c/2251850114/344361`, `https://t.me/c/2251850114/344419`, `https://t.me/c/2251850114/344424`, `https://t.me/c/2251850114/344428`, `https://t.me/c/2251850114/344480`, `https://t.me/c/2251850114/344492`, `https://t.me/c/2251850114/344512`, `https://t.me/c/2251850114/344518`, `https://t.me/c/2251850114/344525`, `https://t.me/c/2251850114/344543`, `https://t.me/c/2251850114/344554`, `https://t.me/c/2251850114/344600`, `https://t.me/c/2251850114/344601`, `https://t.me/c/2251850114/30649/344718`, `https://t.me/c/2251850114/344727`, `https://t.me/c/2251850114/344736`, `https://t.me/c/2251850114/344792`, `https://t.me/c/2251850114/344798`, `https://t.me/c/2251850114/344806`, `https://t.me/c/2251850114/344801`, `https://t.me/c/2251850114/30649/344808`.

  </details>
* **URLs descartadas por serem puramente off-topic/sociais (se houver):** Nenhuma (todas as 64 URLs/endpoints únicas foram preservadas e auditadas; observou-se apenas conversa social/off-topic sem links sobre COVID-19, táxi noturno em Istambul e mercado B2B/freelancing).
* **Trechos inconclusivos / ambíguos / incompletos:**
  * `https://one.google.com/about/explore/for-business-` (The Samuel, `14/12 02:10`) — `[incompleto no chat]` (URL aparentemente truncada após o hífen final).
  * `https://chatgpt.com/?promo_campaig` / `chatgpt.com/?promo_campaig…` (deha, `14/12 05:41–05:42`) — `[incompleto no chat]` (parâmetro de campanha truncado).
  * `discovery-api.intern-ai.org. cn/v1` (Marketing, `13/12 13:58`) — grafia com espaço acidental antes de `cn` (forma correta na L44 e L525: `discovery-api.intern-ai.org.cn/v1`).
  * Serviço de *temp mail* capaz de criar >100 inboxes/dia compatíveis com GitHub (Kerelek Lele & 𝒮𝓎𝓈, `13/12 14:08–14:11`) — nome/link não aparece no texto porque a discussão começou sobre uma imagem ausente no export `.md`.
  * Pedido de verificação de idade (Kerelek Lele, `13/12 19:32`) e bypass de bloqueio do **MEB** no celular (Eren, `14/12 09:19`) — sem identificação da plataforma no primeiro caso e sem resposta conclusiva no segundo.
  * Múltiplas contas estudantis no mesmo dispositivo no Antigravity (Pantear, `14/12 02:38`) e bug de reset do GPT (deha, `14/12 00:22`) — sem detalhes técnicos completos no log.
