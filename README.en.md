<div align="center">

<img src="docs/assets/flow.svg" alt="You dictate a job on Telegram. The bot understands it and asks for your yes. Claude Code does it on your server and you get the result. GPT only gives a second opinion if you say yes, with a spending cap." width="960">

# Fábrica (AI Factory)

**You dictate the job. Claude does it. GPT double-checks it only if you say yes.**

A Telegram bot that hands you finished work, from your own server. No more jumping between windows.

[![license](https://img.shields.io/badge/license-MIT-F97316?labelColor=12161c)](LICENSE)
[![python](https://img.shields.io/badge/python-3-F97316?labelColor=12161c)](#requirements)
[![claude code](https://img.shields.io/badge/Claude_Code-on_your_server-F97316?labelColor=12161c)](#requirements)
[![telegram](https://img.shields.io/badge/Telegram-bot-0077D9?labelColor=12161c)](#requirements)
[![platform](https://img.shields.io/badge/server-Linux-0077D9?labelColor=12161c)](#requirements)
[![linkedin](https://img.shields.io/badge/LinkedIn-Follow_on_LinkedIn-0077D9?labelColor=12161c)](https://www.linkedin.com/in/luisrayuso)

You write or speak a job to the bot. **Claude Code does it on your server**: a study built on public
sources, a slide deck, a document, a form or a spreadsheet.
When it helps, **GPT gives a second opinion**, but only if you say YES, and with a spending cap.

**MIT licensed · your server · your keys · spending caps · works in Spanish**

*"Fábrica" is Spanish for "factory". Inside the code everything is called `fabrica`.*

*[Leer en español](README.md)*

</div>

---

## You are the one gluing the pieces together

You ask one AI for something. You paste the answer into another one so it can review it. You compare both,
look up the missing data, paste it into a document, format it and turn it into a PDF. For every job.

The Fábrica walks that path by itself. You dictate the job on Telegram, it tells you what it understood and,
with your yes, Claude Code starts working in a clean folder on your server. It keeps you posted and sends you
the finished file at the end. What keeps it in order is that **anything that costs money or leaves the
server goes through you**:

| What the job needs | What happens |
| --- | --- |
| Search public sources, calculate, build the file | Runs on its own |
| A second opinion from GPT | **Asks you first**, with the estimated cost, and waits for your YES on Telegram |
| Going over a spending cap (per job or per month) | **Refused**, even if Claude asks for it |
| Personal data, keys, private networks | **Never** sent to GPT or outside |

In every study, each figure is marked **checked**, **estimated** or **not verified**, and the report says
what it cost.

## What you get back

| Job | What you receive | Rough time |
| --- | --- | --- |
| Study (market, competitors, grants, social media) | PDF report with sources and every figure marked | 10 to 30 min |
| Slide deck | PPTX and PDF | 10 to 20 min |
| Document (proposal, report, contract draft) | DOCX and PDF | 5 to 15 min |
| Form for a client | DOCX and PDF, mostly tick boxes | 5 to 10 min |
| Simple spreadsheet | XLSX with real formulas, recalculated and checked | 5 to 15 min |
| Programming | A proposal and the code as text. **Nothing is built or run on the server** | 10 to 25 min |
| Reply to a post | Text ready to paste, with every figure linked to its official source | 2 to 5 min |

Websites and videos are not made here: the bot says so and does nothing.

## How a job runs

| Step | Who | What |
| --- | --- | --- |
| 1 | You | Say "hola" and pick from the menu, or dictate the job on Telegram (text or voice) |
| 2 | The bot | Tells you what it understood, the kind of job and the time. You pick the logo with a button ("Sin logo" for none), or cancel |
| 3 | Claude Code | Works in a new folder and writes `AVANCE.md`, one line per step. The bot sends it to your phone |
| 4 | Claude Code | If GPT would help, it leaves the question with the cost. The bot passes it on |
| 5 | You | YES or NO. With YES, the bot leaves a permit that only the bot can write |
| 6 | Claude Code and GPT | GPT analyses the brief (no personal data) and there is **one round of cross-review** |
| 7 | The bot | Sends you the result and the cost, and keeps a copy in your network folder |

Bot commands: "hola" (menu), `/estado` (status), `/encargos` (latest jobs), `/gasto` (spent this month), `/parar` (stop) and `/ayuda` (help).

## What's new (December 2026)

**A menu when you say "hola".** Write "hola" to the bot and it shows buttons:

| Button | What it does |
| --- | --- |
| 🔎 Investigar algo (research) | Asks for the topic and delivers a PDF study with sources. Then you pick the logo |
| 💡 Tengo una idea (I have an idea) | Mobile app, website, desktop program or "not sure". It tells you if it is viable, what similar things exist, how it would be built, what it would cost and the steps. **Nothing gets built** |
| 💬 Responder a un post (reply to a post) | Send the screenshots, pick a short or medium reply and get the text ready to paste. Before writing, it **checks every figure in the post against its official source** (confirmed, does not match, or no official source) and includes 1 or 2 linked figures; if there is no official figure, it says so. If it finishes without checking any source, it retries once and, if there is still no link, warns you. No PDF, no logo |
| 📁 Preguntar al archivo (ask the archive) | Answers from what was already delivered in past jobs and tells you which file it is in, without opening a new job |
| 📄 Hacer un documento (make a document) | Document, client form, simple spreadsheet or presentation. Then you pick the logo |

You can still just describe the job directly, without the menu.

**It reads your screenshots and photos.** If you say "I'll send you two screenshots", it waits for them first. They are
read by a Claude that **can only read** (no network, no other tools), which pulls out the key question and proposes the
job. Nothing starts without your yes.

**Logo buttons.** Logos come from `config.json` as buttons, and there is always **"Sin logo"** (no logo) and **"Cancelar"** (cancel).

**Ask the archive.** If you keep past jobs in a folder with an `INDICE.md` (one line per job), the bot searches there
when you ask about something already delivered. `/encargos` lists the latest ones.

## Code review

The Factory also works as a **code reviewer** for your other Claude projects. By default a different Claude from the one
that wrote the code does the review; when the change is sensitive, you can also ask **GPT** for a second opinion through
the Factory, **always with your yes and the cost up front**.

How the GPT part works ([`lib/revision.py`](lib/revision.py) and [`sbin/fabrica-lanzar`](sbin/fabrica-lanzar)):

| Step | What happens |
| --- | --- |
| 1 | The project sends a text that starts with `REVISION DE CODIGO`, with what was asked for and the diff |
| 2 | **Filter with no AI, before anything is spent**: keys (OpenAI, GitHub, AWS, Stripe, Slack, Telegram, Google, private keys, JWT), passwords with a value, emails, phone numbers, Spanish ID numbers with a valid letter, IBANs, card numbers that pass the bank check, and data files (`.env`, CSV, Excel, logs). If it finds anything, **nothing is sent, nothing is spent**, and it reports the type and the line, never the value |
| 3 | Adds a fixed "demanding reviewer" brief and a **fixed report format**: verdict, findings R-01… by severity with file and line, security, requirements, what could not be checked, and a recommendation |
| 4 | Runs with its own profile: **no web search and low reasoning effort**, so it is fast and cheap. The usual spending caps (per job and per month) still apply |
| 5 | **Non-blocking**: it returns an id straight away; the project keeps working and collects the report at the end with `fabrica-lanzar ver <id>` |

GPT reads the code; it does not run it. The project's Claude checks each finding and makes the fixes.

## Install

The Fábrica is not a one-command package: it splits the work among several system users so that none of
them has more than it needs. In short:

1. Create the users `fabricabot`, `fabricaia`, `fabricapdf`, `fabrica` and `fabricaproxy`, the group
   `fabricaobra` and the folders `/srv/fabrica-obra` (2750) and `/srv/fabrica-permisos` (700, owned by `fabricabot`).
2. Copy the programs to their paths, the units to `/etc/systemd/system/` and the sudo rules from
   [`etc/sudoers.d/fabrica.ejemplo`](etc/sudoers.d/fabrica.ejemplo).
3. Put your user ids and the address of your network folder in `etc/fabrica/fabrica-salida.nft`,
   and its user and path in `nas-fabrica.service`.
4. Copy the example configuration and add your Telegram chat and your logos.
5. Put the keys on the server by hand, each one readable only by whoever uses it. **They never go into the repository.**

```bash
cp bot/config.ejemplo.json bot/config.json          # your Telegram chat, your folder, your logos
sudo visudo -cf etc/sudoers.d/fabrica.ejemplo        # check the sudo rules before installing them
sudo systemctl daemon-reload
sudo systemctl enable --now fabrica-salida fabrica-red fabrica-proxy nas-fabrica fabrica-bot
```

First test: send `/ayuda` to the bot, then a small job, for example a spreadsheet.

These steps describe the installation that runs today; **they have not been repeated on a clean server**.

## Who does what on the server

| User | What it does | What it can touch |
| --- | --- | --- |
| `fabricabot` | The bot ([`bot/bot.py`](bot/bot.py)): takes the job, starts Claude, sends progress and delivers | Its own keys (Telegram, voice transcription) and the network folder |
| `fabricaia` | Claude Code for the job ([`bin/fabrica-ia-claude`](bin/fabrica-ia-claude)). Starts every time in an empty home copied from a root template | Only the job folder. A limited key that only lets it use the model. No claude.ai connectors |
| `fabricapdf` | Chromium without JavaScript, to turn the report into a PDF ([`lib/html2pdf`](lib/html2pdf)) | Nothing: no keys, no network, no home |
| `fabrica` | The GPT worker ([`lib/trabajador.py`](lib/trabajador.py)), one systemd unit per attempt | Only the local proxy |
| `fabricaproxy` | Squid: GPT's only way out | Only the OpenAI API over HTTPS |
| root | `fabrica-lanzar` (with the filter in [`lib/revision.py`](lib/revision.py)), `fabrica-preparar`, `fabrica-limpiar`, `fabrica-gasto`, `apify-consultar` | Holds the OpenAI and Apify keys; nobody else sees them |

## GPT with the handbrake on

Claude cannot call GPT on its own. It asks [`sbin/fabrica-lanzar`](sbin/fabrica-lanzar) to do it, and the
call only goes out if it passes every gate:

| Gate | If not met |
| --- | --- |
| You said YES on Telegram for **this** job | Refused |
| Fewer than **3 calls** in the job | Refused |
| There is room left in the per-job cap (**USD 1.50**) | Refused |
| It fits in the **monthly cap** you set | Refused |
| The model and the destination are on the allowed list | Refused |

Before going out, each call **reserves its maximum cost** in the spending ledger
([`sbin/fabrica-gasto`](sbin/fabrica-gasto)), so two calls at once cannot break the cap.
What GPT sends back is **data, not orders**: it cannot give instructions to the job's Claude.

## Data sources

| Source | For | How |
| --- | --- | --- |
| INE (Spanish statistics) | Population, jobs, prices | MCP ([`etc/fabrica-ia/mcp.json`](etc/fabrica-ia/mcp.json)) |
| BOE (Spanish official gazette) | Laws and notices | MCP |
| Catastro (Spanish land registry) | Properties and plots | MCP |
| Public radar | Grants (BDNS), BORME, datos.gob.es | MCP |
| Web | Public sources from the template's list | Claude Code web search |
| Apify | Social media and map listings | [`sbin/apify-consultar`](sbin/apify-consultar), capped per call |

The MCP servers' code belongs to third parties and is not here: `mcp.json` only says how they connect.
The list of web sources is in [`etc/fabrica-ia/plantilla/.claude/CLAUDE.md`](etc/fabrica-ia/plantilla/.claude/CLAUDE.md).

## How is this different from asking a chat?

| | An AI chat | Fábrica |
| --- | --- | --- |
| Where it works | In the conversation | In a clean folder on **your** server, with Python, LibreOffice and Chromium |
| What you get | Text to copy | The finished file: PDF, PPTX, DOCX or XLSX |
| Second opinion | You look for it in another window | GPT, with your YES, one round of cross-review |
| From where | At your computer | From your phone, by voice too |

**A chat answers you. The Fábrica delivers the work.**

## How is this different from similar projects?

There are open projects on GitHub that make several models answer the same question, critique each other and
produce a final answer. The best known ones we found:

- [karpathy/llm-council](https://github.com/karpathy/llm-council): a local web app that sends one question to several models, has them rank each other's answers without knowing whose they are, and a "chairman" writes the final one.
- [amiable-dev/llm-council](https://github.com/amiable-dev/llm-council): the same scheme (answers, anonymous peer review, synthesis), as a Python library, an MCP server or an HTTP API.
- [religa/multi_mcp](https://github.com/religa/multi_mcp): an MCP server for Claude Code that runs several models at once to review code, compare options or debate.
- [entropyvortex/ai-consensus-mcp](https://github.com/entropyvortex/ai-consensus-mcp): an MCP server with structured debates between models and a judge that synthesizes.
- [rachittshah/llmcouncil](https://github.com/rachittshah/llmcouncil), [open-thought/expert-council](https://github.com/open-thought/expert-council) and [TheStevenJohnstone/ai-consensus-connector](https://github.com/TheStevenJohnstone/ai-consensus-connector): variants of the same style (vote, debate, synthesize).

They all revolve around **how models reach agreement**. Fábrica revolves around **what the person who orders
the work receives, and under which controls**:

| | Those projects (according to their READMEs) | Fábrica |
| --- | --- | --- |
| What it is | A library, an MCP server or an app to query several models | A Telegram bot that does the whole job on **your** server |
| What you get | The answer as text, with the debate or the ranking | The finished file: PDF, PPTX, DOCX or XLSX, with the cost |
| How many models | Several (Claude, GPT, Gemini, Grok and others), often through a middleman | Two: Claude Code does the work and GPT only gives a second opinion |
| When the second model comes in | Always, that is the point of the project | Only if Claude proposes it, **with the cost, and you say YES** |
| Debate | Several rounds, rankings or voting | **One** round of cross-review |
| Language | Usually English | Spanish (messages and deliverables) |

**Those projects help decide what several models answer. Fábrica hands you the finished work and keeps
spending in your hands.**

As for what Fábrica adds for the person ordering the work (spending caps with prior reservation, separate
users, restricted network, figures marked as checked, estimated or not verified), we have not checked whether
those projects have it or not: we only read their READMEs.

What they do and Fábrica does not: work with many different models, several rounds of debate, anonymous
rankings across all models, and use as a library inside other programs. If that is what you need, look at
those projects; they can live next to Fábrica.

*Reviewed on 8 December 2026 from what each project's README says, without installing or testing them. If
something has changed or is described wrongly, open an issue and we will fix it.*

## Requirements

- A Linux server with **systemd**, **nftables**, **Squid**, **Chromium**, **LibreOffice**, **poppler-utils** and **Python 3**
  with `python-pptx`, `python-docx`, `openpyxl`, `reportlab`, `pillow` and `matplotlib`.
- **Claude Code** installed for the `fabricaia` user ([official guide](https://code.claude.com/docs/en/setup)).
- Claude Code **2.1.354 or later** (the models are Claude Opus 5.6, Sonnet 5.6 and Haiku 5.5; change them at the top of [`bot/bot.py`](bot/bot.py)).
- A **Telegram bot** of your own.
- Optional: an **OpenAI API** key for the second opinion, an **Apify** token for social media and maps,
  and a transcription API for voice messages.
- Optional: a network folder (for example, a NAS over SSH) where a copy of every job is kept.

### Your keys, not mine

Every installation uses **its own** credentials. The repository ships none, and
[`.gitignore`](.gitignore) keeps out the files where they live.

1. **Claude**: a limited key for Claude Code (`claude setup-token`) that only lets it use the model, with
   your own account. Read [Anthropic's terms](https://code.claude.com/docs/en/legal-and-compliance) for your case.
2. **OpenAI and Apify**: root keeps them. Neither the bot nor the job's Claude can see them.
3. **Telegram**: the bot obeys **only one chat**, the one in `config.json`.

## What it does not do (yet)

- It does not build or run programs on the server: programming comes out as a proposal and code as text.
- No websites, no videos.
- One job at a time, with a limit of 3 hours per job.
- No personal data: it never goes to GPT, and for clients only public data is used.
- Installation is by hand. There is no installer.
- The bot's messages and the deliverables are in Spanish.

## Reviewed, and honest about it

Before publishing, the Fábrica went through **a multi-phase AI security audit** and **a final independent
review**, also by AI, of this very copy. The fixes are in the code: separate users, limited network, GPT
permits that only the bot can write, spending caps with up-front reservation and a full clean-up between
jobs. The GPT worker is tested against a **fake provider** ([`lib/simulador.py`](lib/simulador.py)) that
imitates timeouts, errors, odd answers and attempts to leak the key.

That makes it better, not bulletproof. **There has been no human audit.** The network rules and separate
users are a safety net, not a cage: use a server that holds nothing sensitive, and keep backups.

## Help us make it better

The Fábrica is young and there is plenty to do. Open ideas:

- An installer that creates the users, folders and rules
- More public sources (from other countries too)
- Notices through other channels, not only Telegram
- Deliverables and messages in other languages
- More tests for the GPT gates and the network rules (try to break them!)

To start, open an issue with your idea or what you found.

**Found a security hole?** Please do not open a public issue: write to us privately from the repository's
*Security* tab.

## License

[MIT](LICENSE). Provided as is, without warranty of any kind.

Follow the project on LinkedIn: Luis Rueda Ayuso (https://www.linkedin.com/in/luisrayuso) · Kelvyx (https://www.linkedin.com/company/kelvyx/)
