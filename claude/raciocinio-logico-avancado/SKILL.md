---
name: raciocinio-logico-avancado
description: >-
  Método de raciocínio lógico avançado para problemas complexos: escolhe a certa entre 28 técnicas (hipóteses falsificáveis, causa raiz, Kepner-Tregoe, pre-mortem, probabilidade, sistemas, restrições, primeiros princípios, TRIZ, red team) e verifica a conclusão antes de responder. ACIONE quando houver causa desconhecida, várias explicações possíveis, correção que já falhou, bug ou erro técnico difícil, decisão cara ou difícil de reverter, plano ou lançamento a testar contra falhas, estimativa com incerteza, conflito entre requisitos, ou quando o usuário pedir "raciocínio lógico", "análise profunda", "pense a fundo", "causa raiz", "por que isso acontece", "qual a melhor decisão", "quais os riscos". NÃO ACIONE para tarefas rotineiras, correção de texto, consulta de um fato ou execução de um passo já decidido. Se outra skill for a autoridade do assunto, ela manda no conteúdo e esta só no método.
---

# Raciocínio lógico avançado

**Regra central:** escolha a técnica pelo mecanismo do problema. O padrão é uma técnica, e NENHUMA é uma resposta válida. Técnica sobrando gasta contexto e pode piorar o resultado.

## 1. Enquadrar

Antes de escolher, separe:

- **Observado × interpretado.** "O site caiu" é interpretação; "HTTP 500 em /checkout desde 14h" é observação.
- **Resultado esperado.** Achar uma causa, tomar uma decisão, estimar, criar ou testar um plano.
- **Restrições.** Prazo, dinheiro, reversibilidade, quem é afetado.
- **O que falta saber.** Se dá para consultar (arquivo, log, site, conector, busca), consulte em vez de supor. Pergunte ao usuário só o que apenas ele sabe.

## 2. Escolher a técnica

Leia o arquivo escolhido em `references/` antes de aplicar.

**Descobrir a causa**

| Sinal | Arquivo |
|---|---|
| Bug, teste falhando ou erro em código/sistema que será corrigido agora | `debugging/systematic-debugging.md` |
| Várias causas plausíveis | `scientific-method.md` |
| Afeta alguns casos e outros comparáveis não | `kepner-tregoe.md` |
| Causa imediata conhecida, mas o problema volta | `five-whys-plus.md` |
| Documento, painel ou métrica contradiz o comportamento real | `map-territory.md` |
| Consertar aqui quebra ali; ciclos e atrasos | `systems.md` |

**Decidir e estimar**

| Sinal | Arquivo |
|---|---|
| Quanto analisar antes de decidir; custo de desfazer | `reversibility.md` |
| Opções com critérios obrigatórios e desejáveis | `kepner-tregoe.md` |
| Recursos escassos disputados por alternativas | `opportunity-cost.md` |
| Previsão, risco numérico, atualização com evidência | `probabilistic.md` |
| Efeitos além do imediato (incentivos, escala) | `second-order.md` |
| Busca sem fim; falta critério de "bom o bastante" | `bounded-rationality.md` |
| Longevidade de uma tecnologia ou parceiro | `lindy-effect.md` |
| Risco de afirmar sem base | `circle-of-competence.md` |
| Prestes a rejeitar ou aceitar por reflexo | `steel-manning.md` |

**Criar e simplificar**

| Sinal | Arquivo |
|---|---|
| Restrição tratada como fixa sem prova | `first-principles.md` |
| Dois requisitos parecem se excluir | `triz.md` |
| Reflexo de adicionar mais uma camada | `via-negativa.md` |
| O que construir; por que não adotam | `jobs-to-be-done.md` |
| Sem previsão confiável; partir dos meios disponíveis | `effectuation.md` |
| Teste real raro, caro ou irreversível | `thought-experiment.md` |
| Pedido vago, cheio de premissas | `socratic.md` |

**Proteger e executar**

| Sinal | Arquivo |
|---|---|
| Plano ou lançamento prestes a sair | `pre-mortem.md` |
| Segurança de código, login ou API próprios | `red-team.md` |
| Limite, prazo ou capacidade sob incerteza | `margin-of-safety.md` |
| Vazão ou velocidade travada em um ponto | `theory-of-constraints.md` |
| Situação mudando, é preciso agir já | `ooda.md` |
| Não está claro que tipo de problema é | `cynefin.md` |

Dois arquivos parecem servir? Use `model-router.md`, que traz critérios de desempate. Some uma segunda ou terceira técnica (o máximo é três) só quando cada uma responde a uma pergunta que a principal deixa aberta; `model-combination.md` ensina a encadear.

## 3. Executar

1. Siga o *Procedure* do arquivo. Se o caso cair em *When NOT to Use*, troque de técnica uma vez; se ainda não encaixar, raciocine direto.
2. Rode primeiro a checagem mais barata que separa as hipóteses, não a que confirma a favorita.
3. Faça conta com código, não de cabeça.
4. Depois de três correções que falharam, pare e questione a arquitetura ou o enquadramento.

Os arquivos são os originais em inglês. Onde citam `thinking-skills:thinking-<nome>`, leia `references/<nome>.md`. Onde citam `superpowers:test-driven-development`, reproduza a falha com um teste antes de corrigir; em `superpowers:verification-before-completion`, rode a verificação e leia a saída antes de dizer que resolveu.

## 4. Verificar antes de responder

- Que evidência derrubaria esta conclusão? Ela foi procurada?
- A conclusão explica também os casos em que o problema **não** ocorre?
- Está claro o que é fato verificado, o que é inferência e o que é suposição?
- A ação proposta pode ser desfeita? Se não, há piloto, backup ou confirmação do usuário?

Se alguma resposta falhar, volte à etapa correspondente ou declare a lacuna.

## 5. Responder

No idioma do usuário, nesta ordem: conclusão, evidência que a sustenta, o que ainda é incerto e o que mudaria a conclusão, próxima ação. Não narre a técnica nem mostre o formulário *Output* do arquivo, a menos que o usuário peça o raciocínio: ele quer a decisão, não o método.
