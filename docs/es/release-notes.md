| [English](../en/release-notes.md) | [한국어](../ko/release-notes.md) | [简体中文](../zh-CN/release-notes.md) | [日本語](../ja/release-notes.md) | **Español** | [Português (Brasil)](../pt-BR/release-notes.md) |
| :---: | :---: | :---: | :---: | :---: | :---: |

[Inicio](README.md) · [Guía de revisión](review-guide.md) · [Ejemplos de revisión](reviews.md) · **Notas de la versión** · [Licencia](license.md)

# Notas de la versión v0.1.0 de SkillAV

[SkillAV v0.1.0](https://github.com/junha-shin/skillav/releases/tag/v0.1.0) es la primera versión, publicada el 28 de diciembre de 2026. Consulta la [guía de instalación](README.md#instalar-skillav) y los [16 casos ficticios](reviews.md#casos-de-aceptación).

## Funciones destacadas

- **Empieza con un solo archivo.** Pide a tu asistente de IA que compruebe qué puede leer, modificar o enviar una habilidad antes de instalarla.
- **Vuelve a revisar todas las habilidades instaladas al inicio de cada mes.** Usa la [solicitud de revisión mensual](README.md#revisión-mensual-de-todas-las-habilidades-instaladas) para repetir todas las comprobaciones pertinentes con datos actuales, incluso para las versiones sin cambios. Configura aparte un recordatorio o una tarea programada.
- **Mejora la lista de comprobación.** Pregunta qué riesgos podría pasar por alto. Tú decides si adoptas los cambios propuestos.

## Elegir una descarga

| Archivo | Cómo usarlo |
| --- | --- |
| [skillav.zip](https://github.com/junha-shin/skillav/raw/refs/tags/v0.1.0/downloads/skillav.zip) | Súbelo a Claude o a ChatGPT si admite archivos ZIP. Para Codex, extrae primero la carpeta. |
| [SKILL.md](https://github.com/junha-shin/skillav/blob/v0.1.0/skillav/SKILL.md) | Selecciona **Download raw file** para Gemini o un editor de habilidades. |
| [SHA256SUMS](https://github.com/junha-shin/skillav/blob/v0.1.0/downloads/SHA256SUMS) | Compara el hash SHA-256 de la descarga con la entrada del mismo nombre de archivo. |

El ZIP de instalación solo contiene `skillav/SKILL.md`. Los archivos **Source code** de GitHub incluyen el proyecto completo, con la documentación y los ejemplos.

## Alcance y limitaciones

SkillAV contiene un archivo Markdown y ningún script ejecutable. Redacta recomendaciones en inglés. No puede garantizar la seguridad, bloquear instalaciones ni programar revisiones por sí solo.

Los ejemplos ilustran las decisiones esperadas. No se han medido tasas de detección. La guía de instalación sigue la documentación de los proveedores. Al publicarse esta versión aún estaban pendientes las pruebas de instalación en las plataformas.

[Licencia MIT](license.md)

---

[← Ejemplos de revisión](reviews.md) · [Licencia →](license.md)
