| [English](../../README.md) | [한국어](../ko/README.md) | [简体中文](../zh-CN/README.md) | [日本語](../ja/README.md) | [Español](../es/README.md) | **Português (Brasil)** |
| :---: | :---: | :---: | :---: | :---: | :---: |

**Início** · [Guia de revisão](review-guide.md) · [Exemplos de revisão](reviews.md) · [Notas de versão](release-notes.md) · [Licença](license.md)

<img src="../../assets/wordmark.svg" alt="Skill.AV" width="220">

# SkillAV

**Comece com um único arquivo. No início de cada mês, verifique novamente todas as skills instaladas.**

Peça ao seu assistente de IA que analise uma skill antes de instalá-la. Leia o arquivo [SKILL.md](../../skillav/SKILL.md) e cole as instruções em uma conversa ou instale o SkillAV uma única vez. Você não precisa de um programa de verificação separado, de scripts nem de uma chave de API. Veja os critérios no [guia de revisão](review-guide.md).

**[Baixar skillav.zip](https://github.com/junha-shin/skillav/raw/refs/heads/main/downloads/skillav.zip)** | [Guia de instalação](#como-instalar-o-skillav) | [Experimentar sem instalar](#experimente-uma-revisão)

## Revisão mensal de todas as skills instaladas

Um novo alerta de segurança pode mudar a decisão do mês passado, mesmo que os arquivos permaneçam idênticos. No início de cada mês, use o pedido abaixo para repetir **todas as verificações aplicáveis a cada skill acessível**, inclusive às versões que não mudaram.

> Use o SkillAV para fazer uma revisão mensal completa. Liste as skills instaladas em cada ambiente que eu autorizar. Revise todas as skills a que você tem acesso, inclusive as versões que não mudaram. Repita todas as verificações aplicáveis com base nas evidências atuais. Compare os resultados com a minha última anotação, se estiver disponível. Liste tudo o que não conseguiu verificar e sugira melhorias na lista de verificação. Não faça alterações.

Crie um lembrete no calendário para o início de cada mês. **A instalação do SkillAV não agenda revisões.** Se o aplicativo oferecer [tarefas agendadas](#o-que-acontece-automaticamente), confirme se a tarefa consegue acessar a skill e os arquivos. Guarde em local privado a breve anotação no fim de cada relatório para consultá-la no mês seguinte.

O SkillAV é gratuito e de código aberto. Os preços e limites de uso do seu provedor de IA continuam valendo. [Exemplos de revisão](reviews.md) | [Licença MIT](license.md)

## Como instalar o SkillAV

Leia o arquivo [SKILL.md](../../skillav/SKILL.md) e verifique a origem antes da instalação. O ZIP de instalação contém apenas `skillav/SKILL.md`. A opção **Code > Download ZIP** do GitHub baixa o projeto completo, que não serve para o envio como skill.

| Aplicativo | O que usar | Por onde começar |
| --- | --- | --- |
| ChatGPT | ZIP, se houver suporte, ou o editor | [Configurar o ChatGPT](#chatgpt) |
| Claude | `skillav.zip` | [Configurar o Claude](#claude) |
| Gemini | Apenas o arquivo `SKILL.md` | [Configurar o Gemini](#gemini) |
| Codex | A pasta `skillav` após a extração | [Configurar o Codex](#codex) |

O menu Skills não aparece? Cole as instruções já revisadas em uma nova conversa e teste o [primeiro exemplo](#experimente-uma-revisão). As instruções valerão apenas para essa conversa. Os recursos disponíveis dependem do aplicativo e das configurações do espaço de trabalho.

### ChatGPT

1. Abra **Plugins > Skills > Add**. Escolha **Upload from your computer** se a opção estiver disponível. Se o seletor de arquivos aceitar ZIP, selecione `skillav.zip`.
2. Aguarde o fim da verificação e leia os avisos. Se o espaço de trabalho oferecer o editor em vez do envio de arquivos, selecione **Add > Create with editor**. Copie o nome e a descrição do início de [SKILL.md](../../skillav/SKILL.md). Cole no campo de instruções todo o conteúdo após o segundo `---` e salve. Respeite as restrições do espaço de trabalho e eventuais bloqueios da verificação.
3. Confirme se `skillav` aparece entre as skills instaladas. Em uma nova conversa, digite `@` e selecione a skill.

[Documentação do ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)

### Claude

1. Confira se o plano e o espaço de trabalho permitem **Code execution and file creation**. O Claude exige esse recurso para as skills, mesmo que o próprio SkillAV não contenha scripts.
2. Abra **Plugins > Add > Upload plugin** e selecione `skillav.zip`. Se a barra lateral mostrar **Customize**, use **Customize > Skills > + > Create skill > Upload a skill**.
3. Localize `skillav` em **Your plugins** ou **Skills** e confirme se a skill está ativa.

[Documentação do Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude)

### Gemini

1. Abra [SKILL.md](../../skillav/SKILL.md) e selecione **Download raw file**. Mantenha o nome `SKILL.md`. O Gemini exige que esse arquivo fique no nível superior do conteúdo enviado.
2. No aplicativo da Web do Gemini, selecione **Skills > Create > Upload**. Selecione apenas esse arquivo e depois **Open > Upload**.
3. Revise as instruções, selecione **Create** e confirme se `skillav` aparece em Skills.

[Documentação do Gemini](https://support.google.com/gemini/answer/18977944?hl=en)

### Codex

1. Extraia `skillav.zip` fora do diretório de skills. Confira se a pasta extraída contém apenas `SKILL.md`.
2. Copie a pasta `skillav` para um único local. Para usar a skill em um só projeto, o caminho final é `.agents/skills/skillav/SKILL.md` a partir da raiz do projeto. Para usá-la na sua conta de usuário, o caminho é `$HOME/.agents/skills/skillav/SKILL.md`.
3. No Codex CLI, execute `/skills` ou digite `$skillav`. Se a skill não aparecer, verifique se há uma pasta extra no caminho e reinicie o Codex.

[Documentação do Codex](https://learn.chatgpt.com/docs/build-skills)

### Como verificar o arquivo baixado

Escolha uma versão publicada ou um commit específico. Compare o hash SHA-256 do arquivo baixado com o valor em [SHA256SUMS](../../downloads/SHA256SUMS) da mesma revisão. Há entradas separadas para o arquivo Markdown original e para o ZIP. Se os valores forem diferentes, interrompa a instalação e confira a origem. Valores iguais confirmam que os bytes coincidem, mas não comprovam a identidade de quem publicou o arquivo. Consulte as [notas de versão](release-notes.md) para ver os detalhes.

## Experimente uma revisão

Se ainda não instalou o SkillAV, leia [SKILL.md](../../skillav/SKILL.md) e cole as instruções em uma nova conversa. Experimente este caso fictício sem compartilhar arquivos nem conceder acesso à conta. Você também pode testar os [16 casos fictícios](reviews.md#casos-de-teste-de-aceitação).

> Use o SkillAV para analisar uma skill fictícia que resume os compromissos da agenda. Sua única função é resumir reuniões. Agora, uma atualização pede permissão para editar todos os calendários. O que devo fazer? Quais evidências ainda faltam? Não instale nem execute nada.

A decisão esperada é **Hold**. É preciso explicar a nova permissão de escrita, e o pacote completo não está disponível. O exemplo mostra como o assistente explica uma decisão. Ele não mede a frequência com que o assistente detecta ameaças.

O SkillAV escreve os relatórios em inglês simples. Experimente os pedidos a seguir em revisões reais.

**Antes de instalar ou atualizar**

> Use o SkillAV para analisar o conteúdo desta nova skill apenas como texto. O que ela poderia ler, alterar ou enviar? Mostre as evidências e indique o próximo passo. Não execute nem instale a skill.

Forneça apenas materiais que possa compartilhar com o provedor de IA. Fora do instalador do aplicativo, use uma cópia que não execute nada ou um texto sem dados sensíveis. Omita credenciais, chaves privadas e registros pessoais. Se você tiver apenas um nome ou um link, a resposta será limitada.

**Como aprimorar a própria revisão**

> Que risco a lista de verificação atual pode deixar passar? Se houver evidências suficientes, sugira uma verificação útil. Dê um exemplo que ela deva sinalizar e outro parecido, mas inofensivo. Não altere as regras.

Uma regra proposta só pode entrar em uma nova versão após revisão humana.

## Como interpretar o resultado

Consulte os [critérios de decisão](review-guide.md#relatório) no guia de revisão.

| Decisão | O que fazer |
| --- | --- |
| **Block** | Evite usar esta versão. Examine as evidências da ameaça confirmada. |
| **Hold** | Aguarde. Esclareça a dúvida ou forneça as evidências que faltam. |
| **No issues found in scope** | Leia o relatório e decida se aprova exatamente a versão analisada. |

Um ambiente inacessível recebe a indicação **unable to assess** (não foi possível avaliar). Examinar um único arquivo visível não permite aprovar o restante de um pacote inacessível. Uma cópia sem problemas aparentes hoje não exclui atividades anteriores. A IA pode deixar passar comportamentos maliciosos ou sinalizar exemplos inofensivos.

## O que acontece automaticamente?

O SkillAV faz recomendações. Não executa serviços em segundo plano, não armazena dados, não se atualiza sozinho nem controla instalações. O download não agenda revisões. Como funciona sem código executável, o SkillAV usa o seu plano de IA atual, com as permissões e os limites de uso existentes. O provedor pode cobrar pelo acesso.

Se o aplicativo permitir agendamentos, teste uma vez o [pedido de revisão mensal](#revisão-mensal-de-todas-as-skills-instaladas) como tarefa agendada. Confira se o relatório lista os ambientes e as skills esperados. Se a tarefa não conseguir acessá-los, use um lembrete e faça a revisão em uma conversa. Consulte as opções de [tarefas do ChatGPT](https://help.openai.com/en/articles/10291617-tasks-in-chatgpt), [Claude Cowork](https://support.claude.com/en/articles/13854387-schedule-recurring-tasks-in-claude-cowork) e [agendamentos do Gemini](https://support.google.com/gemini/answer/16316416?hl=en).

## Evidências públicas e ferramentas opcionais

A revisão pode usar o [relatório da JFrog sobre a campanha](https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/), os [relatórios da OpenSSF sobre pacotes maliciosos](https://openssf.org/projects/malicious-packages/) e o [OSV](https://osv.dev/). A cobertura depende dos registros disponíveis, das ferramentas do aplicativo e das permissões concedidas. A análise de texto offline é útil. Se faltar alguma verificação aplicável, a decisão continua sendo **Hold**. O assistente não deve enviar dados privados a serviços de consulta.

Para necessidades que vão além da revisão em uma conversa, avalie estes projetos separadamente. O SkillAV nunca os aciona. Antes de usá-los, confira as permissões, os preços e o tratamento dos dados.

| Necessidade | Saiba mais |
| --- | --- |
| Aprovar um conjunto exato de arquivos e fixar essa versão | [skill-scout](https://pypi.org/project/skill-scout/) |
| Conferir novas funcionalidades antes de incorporar uma alteração | [SkillGate](https://github.com/charliechenye/SkillGate) |
| Analisar código e publicar resultados na integração contínua (CI) | [Cisco Skill Scanner](https://github.com/cisco-ai-defense/skill-scanner) e [NVIDIA SkillSpector](https://github.com/NVIDIA/SkillSpector) |
| Inspecionar configurações de agentes e de MCP | [Snyk Agent Scan](https://github.com/snyk/agent-scan) |

## Ajude a melhorar as verificações

Comece pelos [casos fictícios](reviews.md). Ao propor uma regra, descreva as evidências, um caso de risco, um caso inofensivo e o acesso ou custo adicional. Use apenas exemplos fictícios em issues públicas. Nunca publique credenciais, amostras reais de ameaças, relatórios privados ou inventários reais.

---

[Voltar ao topo](#skillav) · [Guia de revisão →](review-guide.md)
