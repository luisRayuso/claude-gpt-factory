<div align="center">

<img src="docs/assets/flujo.svg" alt="Dictas un encargo por Telegram. El bot lo entiende y te pide el sí. Claude Code lo hace en tu servidor y te llega la entrega. GPT solo da una segunda opinión si tú dices sí, con tope de gasto." width="960">

# Fábrica

**Tú dictas el encargo. Claude lo hace. GPT lo contrasta solo si tú dices sí.**

Un bot de Telegram que te devuelve el trabajo hecho, desde tu propio servidor. Se acabó ir de ventana en ventana.

[![license](https://img.shields.io/badge/licencia-MIT-F97316?labelColor=12161c)](LICENSE)
[![python](https://img.shields.io/badge/python-3-F97316?labelColor=12161c)](#requisitos)
[![claude code](https://img.shields.io/badge/Claude_Code-en_tu_servidor-F97316?labelColor=12161c)](#requisitos)
[![telegram](https://img.shields.io/badge/Telegram-bot-0077D9?labelColor=12161c)](#requisitos)
[![platform](https://img.shields.io/badge/servidor-Linux-0077D9?labelColor=12161c)](#requisitos)
[![linkedin](https://img.shields.io/badge/LinkedIn-Seguir_en_LinkedIn-0077D9?labelColor=12161c)](https://www.linkedin.com/in/luisrayuso)

Le escribes o le hablas un encargo al bot. **Claude Code lo hace en tu servidor**: un estudio con fuentes
públicas, una presentación, un documento, un formulario o una hoja Excel.
Cuando aporta, **GPT da una segunda opinión**, pero solo si tú dices SÍ, y con tope de gasto.

**Licencia MIT · tu servidor · tus claves · tope de gasto · en español**

*En inglés la llamamos "AI Factory". Dentro del código todo se llama `fabrica`.*

*[Read in English](README.en.md)*

</div>

---

## Tú eres el que junta las piezas

Le pides algo a una IA. Copias la respuesta en otra para que la revise. Comparas las dos, buscas los datos
que faltan, los pegas en un documento, le das formato y lo pasas a PDF. Para cada encargo.

La Fábrica hace ese recorrido sola. Le dictas el encargo por Telegram, te dice lo que ha entendido y, con
tu sí, Claude Code se pone a trabajar en una carpeta limpia de tu servidor. Te va contando por dónde va y
al final te manda el entregable. Lo que lo mantiene en orden es que **cada cosa que cuesta dinero o sale
fuera pasa por ti**:

| Lo que el encargo necesita | Qué pasa |
| --- | --- |
| Buscar datos en fuentes públicas, calcular, montar el entregable | Lo hace solo |
| Una segunda opinión de GPT | **Te pregunta antes**, con el coste estimado, y espera tu SÍ en Telegram |
| Pasarse del tope de gasto (por encargo o del mes) | **Rechazado**, aunque Claude lo pida |
| Datos personales, claves, redes privadas | **Nunca** salen hacia GPT ni hacia fuera |

En cada estudio, cada dato va marcado como **comprobado**, **estimado** o **sin verificar**, y el informe
dice cuánto ha costado.

## Qué te devuelve

| Encargo | Qué te llega | Tiempo orientativo |
| --- | --- | --- |
| Estudio (mercado, competencia, ayudas, redes) | Informe en PDF con fuentes y cada dato marcado | 10 a 30 min |
| Presentación | PPTX y PDF | 10 a 20 min |
| Documento (propuesta, memoria, contrato a redactar) | DOCX y PDF | 5 a 15 min |
| Formulario para un cliente | DOCX y PDF, casi todo de marcar | 5 a 10 min |
| Hoja Excel sencilla | XLSX con fórmulas reales, recalculado y revisado | 5 a 15 min |
| Programación | Una propuesta y el código en texto. **No se construye ni se ejecuta en el servidor** | 10 a 25 min |
| Respuesta a un post | El texto listo para pegar, con cada dato enlazado a su fuente oficial | 2 a 5 min |

Webs y vídeos no se hacen aquí: el bot lo dice y no hace nada.

## Cómo va un encargo

| Paso | Quién | Qué |
| --- | --- | --- |
| 1 | Tú | Dices «hola» y eliges en el menú, o dictas el encargo por Telegram (texto o voz) |
| 2 | El bot | Te dice lo que ha entendido, el tipo de encargo y el tiempo. Eliges el logo con un botón («Sin logo» si no lleva), o cancelas |
| 3 | Claude Code | Trabaja en una carpeta nueva y escribe `AVANCE.md`, una línea por paso. El bot te la manda al móvil |
| 4 | Claude Code | Si GPT aporta, deja la pregunta con el coste. El bot te la pasa |
| 5 | Tú | SÍ o NO. Con SÍ, el bot deja un permiso que solo él puede escribir |
| 6 | Claude Code y GPT | GPT analiza el expediente (sin datos personales) y hay **una vuelta de crítica cruzada** |
| 7 | El bot | Te manda el entregable y el coste, y guarda una copia en tu carpeta de red |

Órdenes del bot: «hola» (menú), `/estado` (cómo va), `/encargos` (los últimos), `/gasto` (lo gastado este mes), `/parar` y `/ayuda`.

## Novedades (diciembre de 2026)

**Un menú al decir «hola».** Le escribes «hola» al bot y te saca botones:

| Botón | Qué hace |
| --- | --- |
| 🔎 Investigar algo | Te pregunta el tema y sale un estudio en PDF con fuentes. Luego eliges el logo |
| 💡 Tengo una idea | App de móvil, web, programa de PC o Mac, o «no lo sé». Te dice si es viable, qué hay parecido, cómo se haría, cuánto costaría y los pasos. **No se construye nada** |
| 💬 Responder a un post | Le mandas las capturas, eliges respuesta corta o media y te devuelve el texto listo para pegar. Antes de escribir **contrasta cada cifra del post con su fuente oficial** (comprobada, no coincide o sin fuente oficial) y mete 1 o 2 datos con su enlace; si no hay dato oficial, lo dice. Si acaba sin consultar fuentes, lo repite una vez y, si aun así no hay enlace, te avisa. Sin PDF ni logo |
| 📁 Preguntar al archivo | Contesta con lo que ya se entregó en encargos anteriores y te dice en qué fichero está, sin abrir un encargo nuevo |
| 📄 Hacer un documento | Documento, formulario para un cliente, Excel sencillo o presentación. Luego eliges el logo |

Si prefieres, sigues pudiendo contarle el encargo directamente, sin menú.

**Lee tus capturas y fotos.** Si le dices «te mando dos capturas», las espera antes de nada. Las lee un Claude que
**solo puede leer** (sin red ni otras herramientas), saca la pregunta clave y te propone el encargo. No empieza sin tu sí.

**Logo con botones.** Los logos salen de `config.json` como botones, y siempre hay **«Sin logo»** y **«Cancelar»**.

**Preguntar al archivo.** Si guardas los encargos en una carpeta con un `INDICE.md` (una línea por encargo), el bot
busca ahí cuando preguntas por algo ya entregado. `/encargos` lista los últimos.

## Revisión de código

La Fábrica también sirve de **revisor de código** para tus otros proyectos de Claude. Por defecto revisa un Claude
distinto del que escribió el código; cuando el cambio es delicado, puedes pedir además una segunda opinión de **GPT**
a través de la Fábrica, **siempre con tu sí y con el coste delante**.

Cómo funciona la parte de GPT ([`lib/revision.py`](lib/revision.py) y [`sbin/fabrica-lanzar`](sbin/fabrica-lanzar)):

| Paso | Qué pasa |
| --- | --- |
| 1 | El proyecto manda un texto que empieza por `REVISION DE CODIGO`, con lo que se pidió y el diff |
| 2 | **Filtro sin IA, antes de gastar nada**: claves (OpenAI, GitHub, AWS, Stripe, Slack, Telegram, Google, claves privadas, JWT), contraseñas con valor, correos, teléfonos, DNI y NIE con su letra, IBAN, tarjetas que pasan la comprobación de los bancos y ficheros de datos (`.env`, CSV, Excel, registros). Si encuentra algo, **no se manda nada, no cuesta nada** y dice el tipo y la línea, nunca el valor |
| 3 | Pone delante un encargo fijo de revisor exigente y un **formato fijo de informe**: veredicto, fallos R-01… por gravedad con fichero y línea, seguridad, requisitos, lo no comprobable y recomendación |
| 4 | Lanza con un perfil propio: **sin buscador web y con razonamiento bajo**, para que sea rápido y barato. Los topes de siempre (por encargo y al mes) siguen mandando |
| 5 | **No bloquea**: devuelve un número al momento; el proyecto sigue trabajando y recoge el informe al final con `fabrica-lanzar ver <id>` |

GPT lee el código, no lo ejecuta. Quien comprueba cada fallo y corrige es el Claude del proyecto.

## Instalar

La Fábrica no es un paquete de un solo comando: reparte el trabajo entre varios usuarios del sistema para
que ninguno tenga más de lo que necesita. Resumen:

1. Crea los usuarios `fabricabot`, `fabricaia`, `fabricapdf`, `fabrica` y `fabricaproxy`, el grupo
   `fabricaobra` y las carpetas `/srv/fabrica-obra` (2750) y `/srv/fabrica-permisos` (700, de `fabricabot`).
2. Copia los programas a sus rutas, las unidades a `/etc/systemd/system/` y las reglas de sudo de
   [`etc/sudoers.d/fabrica.ejemplo`](etc/sudoers.d/fabrica.ejemplo).
3. Pon en `etc/fabrica/fabrica-salida.nft` los números de tus usuarios y la dirección de tu carpeta de red,
   y en `nas-fabrica.service` su usuario y su ruta.
4. Copia la configuración de ejemplo y pon tu chat de Telegram y tus logos.
5. Pon las claves a mano en el servidor, cada una legible solo por quien la usa. **Nunca van al repositorio.**

```bash
cp bot/config.ejemplo.json bot/config.json          # tu chat de Telegram, tu carpeta, tus logos
sudo visudo -cf etc/sudoers.d/fabrica.ejemplo        # comprueba las reglas de sudo antes de instalarlas
sudo systemctl daemon-reload
sudo systemctl enable --now fabrica-salida fabrica-red fabrica-proxy nas-fabrica fabrica-bot
```

Primera prueba: escribe `/ayuda` al bot y luego un encargo pequeño, por ejemplo una hoja Excel.

Estos pasos describen la instalación que funciona hoy; **no se han repetido en un servidor limpio**.

## Quién hace qué en el servidor

| Usuario | Qué hace | Qué puede tocar |
| --- | --- | --- |
| `fabricabot` | El bot ([`bot/bot.py`](bot/bot.py)): recibe el encargo, lanza a Claude, manda el avance y entrega | Sus claves (Telegram, transcripción de voz) y la carpeta de red |
| `fabricaia` | Claude Code del encargo ([`bin/fabrica-ia-claude`](bin/fabrica-ia-claude)). Arranca cada vez en una casa vacía, copiada de una plantilla de root | Solo la carpeta del encargo. Una llave limitada que solo sirve para usar el modelo. Sin conectores de claude.ai |
| `fabricapdf` | Chromium sin JavaScript, para pasar el informe a PDF ([`lib/html2pdf`](lib/html2pdf)) | Nada: sin claves, sin red, sin casa |
| `fabrica` | El trabajador de GPT ([`lib/trabajador.py`](lib/trabajador.py)), una unidad de systemd por intento | Solo el proxy local |
| `fabricaproxy` | Squid: el único camino de GPT hacia fuera | Solo la API de OpenAI por HTTPS |
| root | `fabrica-lanzar` (con el filtro de [`lib/revision.py`](lib/revision.py)), `fabrica-preparar`, `fabrica-limpiar`, `fabrica-gasto`, `apify-consultar` | Guarda las claves de OpenAI y Apify; nadie más las ve |

## GPT con freno de mano

Claude no puede llamar a GPT por su cuenta. Pide a [`sbin/fabrica-lanzar`](sbin/fabrica-lanzar) que lo
haga, y la llamada solo sale si pasa todas estas puertas:

| Puerta | Si no se cumple |
| --- | --- |
| Dijiste SÍ en Telegram para **este** encargo | Rechazado |
| Menos de **3 llamadas** en el encargo | Rechazado |
| Queda margen del tope por encargo (**1,50 $**) | Rechazado |
| Cabe en el **tope mensual** que tú pones | Rechazado |
| El modelo y el destino están en la lista permitida | Rechazado |

Antes de salir, cada llamada **reserva su coste máximo** en la libreta de gasto
([`sbin/fabrica-gasto`](sbin/fabrica-gasto)), así que dos llamadas a la vez no pueden pasarse del tope.
Lo que devuelve GPT son **datos, no órdenes**: no puede dar instrucciones al Claude del encargo.

## Fuentes de datos

| Fuente | Para qué | Cómo |
| --- | --- | --- |
| INE | Población, empleo, precios | MCP ([`etc/fabrica-ia/mcp.json`](etc/fabrica-ia/mcp.json)) |
| BOE | Normas y anuncios | MCP |
| Catastro | Inmuebles y parcelas | MCP |
| Radar público | Ayudas (BDNS), BORME, datos.gob.es | MCP |
| Web | Fuentes públicas de la lista de la plantilla | Búsqueda web de Claude Code |
| Apify | Redes sociales y fichas de mapas | [`sbin/apify-consultar`](sbin/apify-consultar), con tope por llamada |

El código de los servidores MCP es de terceros y no está aquí: `mcp.json` solo dice cómo se conectan.
La lista de fuentes web está en [`etc/fabrica-ia/plantilla/.claude/CLAUDE.md`](etc/fabrica-ia/plantilla/.claude/CLAUDE.md).

## ¿En qué se diferencia de preguntarle a un chat?

| | Un chat de IA | Fábrica |
| --- | --- | --- |
| Dónde trabaja | En la conversación | En una carpeta limpia de **tu** servidor, con Python, LibreOffice y Chromium |
| Qué te llega | Texto para copiar | El fichero terminado: PDF, PPTX, DOCX o XLSX |
| Segunda opinión | La buscas tú en otra ventana | GPT, con tu SÍ, una vuelta de crítica cruzada |
| Desde dónde | Delante del ordenador | Desde el móvil, también con la voz |

**Un chat te contesta. La Fábrica te entrega el trabajo.**

## ¿En qué se diferencia de otros proyectos parecidos?

Existen proyectos abiertos en GitHub que ponen a varios modelos a contestar la misma pregunta, a criticarse
entre ellos y a dar una respuesta final. Los más conocidos que hemos encontrado:

- [karpathy/llm-council](https://github.com/karpathy/llm-council): una aplicación web local que manda una pregunta a varios modelos, los hace puntuar las respuestas de los demás sin saber de quién son y un "presidente" redacta la final.
- [amiable-dev/llm-council](https://github.com/amiable-dev/llm-council): el mismo esquema (respuestas, revisión anónima entre pares, síntesis), como biblioteca de Python, servidor MCP o API HTTP.
- [religa/multi_mcp](https://github.com/religa/multi_mcp): servidor MCP para Claude Code que lanza varios modelos a la vez para revisar código, comparar opciones o debatir.
- [entropyvortex/ai-consensus-mcp](https://github.com/entropyvortex/ai-consensus-mcp): servidor MCP con debates estructurados entre modelos y un juez que sintetiza.
- [rachittshah/llmcouncil](https://github.com/rachittshah/llmcouncil), [open-thought/expert-council](https://github.com/open-thought/expert-council) y [TheStevenJohnstone/ai-consensus-connector](https://github.com/TheStevenJohnstone/ai-consensus-connector): variantes del mismo estilo (votar, debatir, sintetizar).

Todos giran en torno a **cómo se ponen de acuerdo los modelos**. La Fábrica gira en torno a **qué le llega a
quien encarga el trabajo, y con qué controles**:

| | Esos proyectos (según sus README) | Fábrica |
| --- | --- | --- |
| Qué es | Una biblioteca, un servidor MCP o una aplicación para consultar a varios modelos | Un bot de Telegram que hace el encargo completo en **tu** servidor |
| Qué te llega | La respuesta en texto, con el debate o el ranking | El fichero terminado: PDF, PPTX, DOCX o XLSX, con el coste |
| Cuántos modelos | Varios (Claude, GPT, Gemini, Grok y otros), a menudo a través de un intermediario | Dos: Claude Code hace el trabajo y GPT solo da una segunda opinión |
| Cuándo entra el segundo modelo | Siempre, es el punto del proyecto | Solo si Claude lo propone, **con el coste, y tú dices SÍ** |
| Debate | Varias rondas, rankings o votación | **Una** vuelta de crítica cruzada |
| Idioma | Normalmente inglés | Español (mensajes y entregables) |

**Esos proyectos ayudan a decidir qué responden varios modelos. La Fábrica te entrega el trabajo hecho y te
deja el control del gasto.**

De lo que la Fábrica añade para quien encarga el trabajo (tope de gasto con reserva previa, usuarios
separados, red limitada, datos marcados como comprobados, estimados o sin verificar), no hemos comprobado si
esos proyectos lo tienen o no: solo hemos leído sus README.

Lo que ellos hacen y la Fábrica no: trabajar con muchos modelos distintos, varias rondas de debate, rankings
anónimos entre todos los modelos y uso como biblioteca dentro de otros programas. Si eso es lo que buscas,
mira esos proyectos; pueden vivir al lado de la Fábrica.

*Revisado el 8 de diciembre de 2026 a partir de lo que cuenta el README de cada proyecto, sin instalarlos ni
probarlos. Si algo ha cambiado o está mal contado, abre un issue y lo corregimos.*

## Requisitos

- Un servidor Linux con **systemd**, **nftables**, **Squid**, **Chromium**, **LibreOffice**, **poppler-utils** y **Python 3**
  con `python-pptx`, `python-docx`, `openpyxl`, `reportlab`, `pillow` y `matplotlib`.
- **Claude Code** instalado para el usuario `fabricaia` ([guía oficial](https://code.claude.com/docs/en/setup)).
- Claude Code **2.1.354 o posterior** (los modelos son Claude Opus 5.6, Sonnet 5.6 y Haiku 5.5; se cambian al principio de [`bot/bot.py`](bot/bot.py)).
- Un **bot de Telegram** propio.
- Opcional: una clave de la **API de OpenAI** para la segunda opinión, un token de **Apify** para redes y
  mapas, y una API de transcripción para los mensajes de voz.
- Opcional: una carpeta de red (por ejemplo, una NAS por SSH) donde se guarda la copia de cada encargo.

### Tus claves, no las mías

Cada instalación usa **sus propias** credenciales. El repositorio no trae ninguna, y
[`.gitignore`](.gitignore) deja fuera los ficheros donde se guardan.

1. **Claude**: una llave limitada para Claude Code (`claude setup-token`) que solo sirve para usar el
   modelo, con tu propia cuenta. Lee las
   [condiciones de Anthropic](https://code.claude.com/docs/en/legal-and-compliance) para tu caso.
2. **OpenAI y Apify**: las guarda root. Ni el bot ni el Claude del encargo las ven.
3. **Telegram**: el bot obedece **solo a un chat**, el que pongas en `config.json`.

## Lo que no hace (todavía)

- No construye ni ejecuta programas en el servidor: la programación sale como propuesta y código en texto.
- No hace webs ni vídeos.
- Trabaja un encargo cada vez, con un máximo de 3 horas por encargo.
- Sin datos personales: nunca van a GPT, y de clientes solo se usan datos públicos.
- La instalación es a mano. No hay instalador.
- Los mensajes del bot y los entregables están en español.

## Revisada, y sin exagerar

Antes de publicarla, la Fábrica pasó **una auditoría de seguridad por IA en varias fases** y **una revisión
final independiente**, también por IA, sobre esta misma copia. Los arreglos están en el código: usuarios
separados, red limitada, permisos de GPT que solo escribe el bot, topes de gasto con reserva previa y
limpieza completa entre encargos. El trabajador de GPT se prueba contra un **proveedor simulado**
([`lib/simulador.py`](lib/simulador.py)) que imita cortes, errores, respuestas raras e intentos de sacar la clave.

Eso la hace mejor, no invulnerable. **No hay auditoría humana.** Las reglas de red y los usuarios separados
son una red de seguridad, no una jaula: usa un servidor que no comparta nada delicado y haz copias.

## Ayúdanos a mejorarla

La Fábrica es joven y hay mucho por hacer. Ideas abiertas:

- Un instalador que cree los usuarios, las carpetas y las reglas
- Más fuentes públicas (de otros países también)
- Avisos por otros canales, no solo Telegram
- Entregables y mensajes en otros idiomas
- Más pruebas de las puertas de GPT y de las reglas de red (¡intenta romperlas!)

Para empezar, abre un *issue* con lo que propones o lo que has encontrado.

**¿Has encontrado un fallo de seguridad?** Por favor, no abras un *issue* público: escríbenos en privado
desde la pestaña *Security* del repositorio.

## Licencia

[MIT](LICENSE). Se entrega tal cual, sin garantía de ningún tipo.

Sigue el proyecto en LinkedIn: Luis Rueda Ayuso (https://www.linkedin.com/in/luisrayuso) · Kelvyx (https://www.linkedin.com/company/kelvyx/)
