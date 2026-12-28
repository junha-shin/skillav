| [English](../../README.md) | [한국어](../ko/README.md) | [简体中文](../zh-CN/README.md) | [日本語](../ja/README.md) | **Español** | [Português (Brasil)](../pt-BR/README.md) |
| :---: | :---: | :---: | :---: | :---: | :---: |

**Inicio** · [Guía de revisión](review-guide.md) · [Ejemplos de revisión](reviews.md) · [Notas de la versión](release-notes.md) · [Licencia](license.md)

<img src="../../assets/wordmark.svg" alt="Skill.AV" width="220">

# SkillAV

**Empieza con un solo archivo. Al inicio de cada mes, vuelve a revisar todas las habilidades instaladas.**

Pide a tu asistente de IA que revise una habilidad antes de instalarla. Lee [SKILL.md](../../skillav/SKILL.md) y pega las instrucciones en un chat o instala SkillAV una sola vez. No necesitas un escáner adicional, scripts ni una clave de API. Consulta los criterios en la [guía de revisión](review-guide.md).

**[Descargar skillav.zip](https://github.com/junha-shin/skillav/raw/refs/heads/main/downloads/skillav.zip)** | [Guía de instalación](#instalar-skillav) | [Probar sin instalar](#probar-una-revisión)

## Revisión mensual de todas las habilidades instaladas

Un aviso de seguridad nuevo puede cambiar la decisión del mes anterior aunque los archivos sigan iguales. Al inicio de cada mes, usa esta solicitud para repetir **todas las comprobaciones pertinentes para cada habilidad accesible**, incluidas las versiones sin cambios.

> Usa SkillAV para hacer una revisión mensual completa. Enumera las habilidades instaladas en cada entorno que autorice. Vuelve a revisar todas las habilidades a las que tengas acceso, aunque su versión no haya cambiado. Repite todas las comprobaciones pertinentes con la información más reciente. Compara los resultados con mi última nota si está disponible. Indica qué no pudiste verificar y sugiere mejoras para la lista de comprobación. No hagas ningún cambio.

Crea un recordatorio en el calendario para el inicio de cada mes. **Instalar SkillAV no programa las revisiones.** Si tu aplicación admite [tareas programadas](#qué-se-ejecuta-automáticamente), comprueba que la tarea tenga acceso a SkillAV y a los archivos. Guarda en privado la nota breve al final de cada informe para consultarla el mes siguiente.

SkillAV es gratuito y de código abierto. Se aplican las tarifas y los límites de uso de tu proveedor de IA. [Ejemplos de revisión](reviews.md) | [Licencia MIT](license.md)

## Instalar SkillAV

Lee [SKILL.md](../../skillav/SKILL.md) y verifica su procedencia antes de instalarlo. El ZIP de instalación solo contiene `skillav/SKILL.md`. La opción **Code > Download ZIP** de GitHub incluye el proyecto completo y no sirve para subir la habilidad.

| Aplicación | Qué usar | Por dónde empezar |
| --- | --- | --- |
| ChatGPT | ZIP si se admite, o el editor | [Configurar ChatGPT](#chatgpt) |
| Claude | `skillav.zip` | [Configurar Claude](#claude) |
| Gemini | Solo el archivo `SKILL.md` | [Configurar Gemini](#gemini) |
| Codex | La carpeta `skillav` descomprimida | [Configurar Codex](#codex) |

Si no ves el menú Skills, pega las instrucciones revisadas en un chat nuevo y prueba el [primer ejemplo](#probar-una-revisión). Se aplican solo a esa conversación. Las funciones disponibles dependen de la aplicación y de la configuración del espacio de trabajo.

### ChatGPT

1. Abre **Plugins > Skills > Add**. Elige **Upload from your computer** si aparece. Selecciona `skillav.zip` si el selector de archivos acepta ZIP.
2. Espera a que termine el análisis y revisa los avisos. Si el espacio de trabajo ofrece el editor en lugar de la carga de archivos, selecciona **Add > Create with editor**. Copia el nombre y la descripción del encabezado de [SKILL.md](../../skillav/SKILL.md). Pega en el campo de instrucciones todo lo que sigue al segundo `---` y guarda los cambios. Respeta las restricciones del espacio de trabajo y los bloqueos del análisis.
3. Comprueba que `skillav` aparezca entre las habilidades instaladas. Escribe `@` en un chat nuevo y selecciónala.

[Documentación de ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)

### Claude

1. Comprueba que tu plan y tu espacio de trabajo permitan **Code execution and file creation**. Claude exige esta función para usar habilidades. SkillAV no contiene scripts.
2. Abre **Plugins > Add > Upload plugin** y selecciona `skillav.zip`. Si ves **Customize** en la barra lateral, usa **Customize > Skills > + > Create skill > Upload a skill**.
3. Busca `skillav` en **Your plugins** o **Skills** y comprueba que esté activa.

[Documentación de Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude)

### Gemini

1. Abre [SKILL.md](../../skillav/SKILL.md) y selecciona **Download raw file**. Conserva el nombre `SKILL.md`. Gemini busca ese archivo en el nivel superior de la carga.
2. En la aplicación web de Gemini, selecciona **Skills > Create > Upload**. Elige solo ese archivo y pulsa **Open > Upload**.
3. Revisa las instrucciones, selecciona **Create** y comprueba que `skillav` aparezca en Skills.

[Documentación de Gemini](https://support.google.com/gemini/answer/18977944?hl=en)

### Codex

1. Descomprime `skillav.zip` fuera del directorio de habilidades. Comprueba que la carpeta extraída solo contenga `SKILL.md`.
2. Copia la carpeta `skillav` en una sola ubicación. Para un proyecto, la ruta final es `.agents/skills/skillav/SKILL.md` desde la raíz del proyecto. Para tu cuenta de usuario, es `$HOME/.agents/skills/skillav/SKILL.md`.
3. En Codex CLI, ejecuta `/skills` o escribe `$skillav`. Si no aparece la habilidad, comprueba si hay una carpeta anidada de más y reinicia Codex.

[Documentación de Codex](https://learn.chatgpt.com/docs/build-skills)

### Verificar una descarga

Elige una versión publicada o un commit concreto. Compara el SHA-256 de tu descarga con el de [SHA256SUMS](../../downloads/SHA256SUMS) de esa misma revisión. El archivo Markdown y el ZIP tienen entradas independientes. Si los valores difieren, detente y comprueba la procedencia. Una coincidencia confirma que los bytes son idénticos, pero no identifica a quien los publicó. Consulta las [notas de la versión](release-notes.md) para más detalles.

## Probar una revisión

Si aún no has instalado SkillAV, lee [SKILL.md](../../skillav/SKILL.md) y pega las instrucciones en un chat nuevo. Prueba este caso ficticio sin compartir archivos ni dar acceso a tu cuenta. También puedes probar los [16 casos ficticios](reviews.md#casos-de-aceptación).

> Usa SkillAV para revisar una habilidad ficticia que resume el calendario. Su única función es resumir reuniones. Ahora una actualización solicita permiso para editar todos los calendarios. ¿Qué debo hacer y qué pruebas faltan? No instales ni ejecutes nada.

El resultado esperado es **Hold**. Falta una explicación del nuevo permiso de escritura y no se dispone del paquete completo. Este ejemplo permite comprobar cómo explica su decisión el asistente. No mide la tasa de detección de amenazas.

SkillAV redacta los informes en inglés sencillo. Prueba estas solicitudes para revisiones reales.

**Antes de instalar o actualizar**

> Usa SkillAV para revisar como texto esta propuesta de habilidad. ¿Qué podría leer, modificar o enviar? Muéstrame las pruebas e indícame qué hacer a continuación. No la ejecutes ni la instales.

Comparte solo material que puedas facilitar a tu proveedor de IA. Usa una copia que no se ejecute o texto con los datos sensibles ocultos, fuera del instalador de la aplicación. Omite credenciales, claves privadas y registros personales. Si solo tienes un nombre o un enlace, la respuesta será limitada.

**Mejorar la revisión**

> ¿Qué riesgo podría pasar por alto la lista de comprobación actual? Propón una comprobación útil si hay pruebas que la respalden. Da un ejemplo que deba detectar y otro similar pero inofensivo. No cambies las reglas.

Una persona debe revisar cada propuesta antes de incorporarla a una nueva versión.

## Interpretar el resultado

Consulta los [criterios de decisión](review-guide.md#informe) en la guía de revisión.

| Decisión | Qué hacer |
| --- | --- |
| **Block** | Evita usar esta versión. Revisa las pruebas de la amenaza confirmada. |
| **Hold** | Haz una pausa. Resuelve la duda o aporta las pruebas que faltan. |
| **No issues found in scope** | Lee el informe y decide si apruebas exactamente esta versión. |

Si no se puede acceder a un entorno, se indica **unable to assess**. Revisar un archivo visible no permite validar un paquete que no se ha visto completo. Una copia limpia hoy no descarta actividad anterior. La IA puede pasar por alto conductas maliciosas o señalar ejemplos inofensivos.

## ¿Qué se ejecuta automáticamente?

SkillAV ofrece recomendaciones. Carece de servicios en segundo plano, almacenamiento, actualizaciones automáticas y controles de instalación. Descargarlo no programa revisiones. Funciona sin código, con el plan, los permisos y los límites de uso de tu servicio de IA. El proveedor puede cobrar por el acceso.

Si tu aplicación permite programar tareas, prueba una vez la [solicitud de revisión mensual](#revisión-mensual-de-todas-las-habilidades-instaladas) como tarea programada. Confirma que el informe incluya los entornos y las habilidades esperados. Si la tarea no tiene acceso, usa un recordatorio y realiza la revisión en un chat. Consulta [Tareas de ChatGPT](https://help.openai.com/en/articles/10291617-tasks-in-chatgpt), [Claude Cowork](https://support.claude.com/en/articles/13854387-schedule-recurring-tasks-in-claude-cowork) y [Programación en Gemini](https://support.google.com/gemini/answer/16316416?hl=en).

## Fuentes públicas y herramientas opcionales

La revisión puede usar el [informe de campaña de JFrog](https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/), los [informes de paquetes maliciosos de OpenSSF](https://openssf.org/projects/malicious-packages/) y [OSV](https://osv.dev/). La cobertura depende de los registros disponibles, las herramientas de la aplicación y los permisos. La revisión de texto sin conexión es útil. Si falta alguna comprobación pertinente, la decisión sigue siendo **Hold**. El asistente no debe enviar datos privados a un servicio de consulta.

Para otras necesidades, evalúa estos proyectos por separado. SkillAV nunca los ejecuta. Comprueba antes los permisos, los precios y el tratamiento de los datos.

| Necesidad | Más información |
| --- | --- |
| Aprobar un conjunto exacto de archivos y fijar su versión | [skill-scout](https://pypi.org/project/skill-scout/) |
| Comprobar nuevas funciones antes de integrar cambios | [SkillGate](https://github.com/charliechenye/SkillGate) |
| Analizar código y publicar resultados en CI | [Cisco Skill Scanner](https://github.com/cisco-ai-defense/skill-scanner) y [NVIDIA SkillSpector](https://github.com/NVIDIA/SkillSpector) |
| Inspeccionar configuraciones de agentes y MCP | [Snyk Agent Scan](https://github.com/snyk/agent-scan) |

## Contribuir a mejorar las comprobaciones

Empieza por los [casos ficticios](reviews.md). Al proponer una regla, describe las pruebas, un caso de riesgo, otro inofensivo y el acceso o coste adicional. Usa solo ejemplos ficticios en los issues públicos. Nunca publiques credenciales, muestras reales, informes privados ni inventarios reales.

---

[Volver arriba](#skillav) · [Guía de revisión →](review-guide.md)
