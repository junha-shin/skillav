| [English](../en/release-notes.md) | [한국어](../ko/release-notes.md) | [简体中文](../zh-CN/release-notes.md) | [日本語](../ja/release-notes.md) | [Español](../es/release-notes.md) | **Português (Brasil)** |
| :---: | :---: | :---: | :---: | :---: | :---: |

[Início](README.md) · [Guia de revisão](review-guide.md) · [Exemplos de revisão](reviews.md) · **Notas de versão** · [Licença](license.md)

# Notas de versão do SkillAV v0.1.0

O [SkillAV v0.1.0](https://github.com/junha-shin/skillav/releases/tag/v0.1.0) é a primeira versão do projeto, publicada em 28 de dezembro de 2026. Consulte o [guia de instalação](README.md#como-instalar-o-skillav) e os [16 casos fictícios](reviews.md#casos-de-teste-de-aceitação).

## Destaques

- **Comece com um único arquivo.** Antes de instalar uma skill, peça ao seu assistente de IA que verifique o que ela pode ler, alterar ou enviar.
- **No início de cada mês, verifique novamente todas as skills instaladas.** Use o [pedido de revisão mensal](README.md#revisão-mensal-de-todas-as-skills-instaladas) para repetir todas as verificações aplicáveis com base nas evidências atuais, mesmo para as versões que não mudaram. Configure um lembrete ou uma tarefa agendada separadamente.
- **Aprimore a lista de verificação.** Pergunte o que as verificações atuais podem deixar passar. Você decide se adota uma alteração proposta.

## Qual arquivo baixar

| Arquivo | Como usar |
| --- | --- |
| [skillav.zip](https://github.com/junha-shin/skillav/raw/refs/tags/v0.1.0/downloads/skillav.zip) | Envie o arquivo ao Claude ou ao ChatGPT, se o envio de ZIP estiver disponível. Para o Codex, extraia a pasta primeiro. |
| [SKILL.md](https://github.com/junha-shin/skillav/blob/v0.1.0/skillav/SKILL.md) | Escolha **Download raw file** para usar o arquivo no Gemini ou em um editor de skills. |
| [SHA256SUMS](https://github.com/junha-shin/skillav/blob/v0.1.0/downloads/SHA256SUMS) | Compare o hash SHA-256 do arquivo baixado com a entrada de mesmo nome. |

O ZIP de instalação contém apenas `skillav/SKILL.md`. Os arquivos compactados em **Source code** no GitHub incluem todo o projeto, com documentação e exemplos.

## Escopo e limitações

O SkillAV contém um único arquivo Markdown e nenhum script executável. Ele escreve as recomendações em inglês. Não pode garantir a segurança, bloquear instalações ou agendar revisões por conta própria.

Os exemplos ilustram as decisões esperadas. As taxas de detecção não foram medidas. O guia de instalação segue a documentação dos provedores. Quando esta versão foi publicada, os testes de instalação nas plataformas ainda estavam pendentes.

[Licença MIT](license.md)

---

[← Exemplos de revisão](reviews.md) · [Licença →](license.md)
