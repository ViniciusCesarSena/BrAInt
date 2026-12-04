# Fluxo de desenvolvimento e Kanban

Fonte de verdade: GitHub Issues + GitHub Projects quando provisionado. IDs BR são permanentes e não coincidem necessariamente com o número da issue. Consulte docs/backlog.md.

| Coluna | Entrada | Saída |
|---|---|---|
| Backlog | Issue registrada | Escopo e dependências revisados |
| Ready | Dependências concluídas, aceite definido e autorização | Branch e plano |
| In Progress | Implementação autorizada | PR e evidências |
| Review | PR aberto | Revisão humana |
| Validation | Revisão aprovada | Testes, playtest e critérios verificados |
| Blocked | Dependência ou impedimento identificado | Motivo resolvido e retorno ao estado anterior |
| Done | Aceite, integração e aprovação | Reabrir se regressão comprovada |

WIP: inicialmente 1 implementação; até 2 independentes com autorização. Review até 2; Validation até 2. Não fechar por mera geração de código. Bloqueio exige motivo, dependência e próximo passo. A issue fechada não substitui a evidência de conclusão.

## Campos planejados
Status, Fase F0–F8, Prioridade P0–P2, Área, responsável, milestone, PR, dependências e critérios. GitHub Issues contém dependências em IDs BR; campos e milestones podem ser provisionados via script. Não fixar datas sem estimativa e aprovação.

## Definition of Ready
Escopo e não objetivos claros, dependências concluídas, critérios verificáveis, plano e risco registrados; autorização humana.

## Definition of Done
Critérios aceitos, testes executados e evidências anexadas, CI quando aplicável, documentação e rollback, sem regressões conhecidas, revisão e merge autorizados. Atualizar quadro.

## Sessões de vibe coding
Iniciar com issue BR-NNN, pedir plano antes do código, inspecionar diff, executar testes, playtest quando aplicável e exigir relatório honesto. Não solicitar ao agente "faça todas as issues". PRs pequenos, uma mudança coerente por PR. Épicos grandes devem virar issues filhas antes de execução.

## Quadro inicial (snapshot)
Ready: BR-001. Backlog: BR-002 a BR-100. In Progress/Review/Validation/Blocked/Done: vazio. Não confundir snapshot com status vivo.
