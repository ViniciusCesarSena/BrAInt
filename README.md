# brAInt — AI-native game development ecosystem

> Built by many. Directed by you.

BrAInt (Brain + Ant + AI) é um ecossistema proposto de desenvolvimento de jogos, inspirado em colônias de formigas. Une runtime, editor visual, ferramentas nativas de criação e agentes especializados. **Estado atual: planejamento, não há engine implementada.**

## Princípios
- AI-native, nunca AI-only; humanos e agentes compartilham operações do mesmo núcleo.
- Ferramentas nativas 2D/3D, geometria, animação, materiais, mundo, áudio, UI, VFX e lógica. Plugins externos (Tripo, Mixamo, Blender e MCP) são opcionais.
- API-native (BYOK), Agent-native (Codex, Claude Code, Antigravity via interfaces oficiais) e Local-native. API separada não obrigatória; respeitar autenticação, condições e limites dos fornecedores.
- IDs persistentes, consultas estruturadas, contexto seletivo, diffs e metadados de binários.
- Point & Fix: selecionar objeto durante playtest, capturar evidência, testar e aprovar correção.
- Colony: agentes especializados, tarefas delimitadas, estado versionado, custos, conflitos e aprovação humana.
- Runtime exportado independente de IA de desenvolvimento; nenhum LLM necessário para jogos comuns.
- Eficiência e qualidade medidas por benchmark, não presumidas.

## Comece aqui
| Documento | Finalidade |
|---|---|
| [Issues](../../issues) | 100 tarefas planejadas |
| [Backlog e dependências](docs/backlog.md) | Índice BR-NNN e fases |
| [AGENTS.md](AGENTS.md) | Regras obrigatórias de vibe coding |
| [Arquitetura](docs/architecture.md) | Fronteiras, requisitos e gates |
| [Fluxo Kanban](docs/workflow.md) | Status, WIP, aceite e aprovação |
| [Provisionamento GitHub Projects](scripts/setup-project.py) | Criar quadro usando autenticação local autorizada |

## Primeiro alvo
Arena 3D pequena que demonstre criação nativa, edição em playtest, controle por agentes externos e regressões. 2D permanece requisito; Windows desktop é o primeiro alvo proposto. Stack e prazos pendentes de ADRs e POCs.

## Licença e marca
Repositório público não equivale a licença open source. Licença e marca aguardam decisão do proprietário; não incluir código proprietário, ativos sem autorização ou segredos. Identidade visual provisória em vermelho, preto e branco; logo minimalista de formiga será decidido posteriormente.

**Primeira tarefa:** [BR-001](../../issues/1). Não iniciar todas as tarefas simultaneamente. Não considerar issue concluída sem teste e aprovação.
