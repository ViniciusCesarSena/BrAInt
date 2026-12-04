# Arquitetura proposta — BrAInt

## Visão
Engine e estúdio integrado de jogos 2D/3D, AI-native e human-editable. BrAInt combina Brain, Ant e AI: colônias de especialistas cooperam por estado compartilhado. Logo minimalista de formiga e paleta vermelha ficam para F8.

## Fronteiras
| Módulo | Responsabilidade |
|---|---|
| Core | Entidades, schemas, relações, queries, comandos, transações, eventos, persistência e versionamento |
| Engine | ECS, render 2D/3D, física, áudio, input, scripting, navegação, UI, recursos e rede |
| Studio | Editor visual: viewport, explorer, inspector, assets, console, profiler, timeline, projetos |
| Forge | Ferramentas nativas de geometria, animação, materiais, mundo, sprites, áudio, UI e VFX |
| Logic / Design | Código e grafos, módulos reutilizáveis de gameplay, GDD vivo, lore e balanceamento |
| Sandbox / Scout | Playtest, seleção, snapshots, replay, Live Edit, Point & Fix, testes, diagnósticos e métricas |
| Colony / Nest / Pheromone | DAG de tarefas, workers dinâmicos, memória com proveniência, eventos e coordenação |
| Perception | Recuperação por níveis: IDs, propriedades, relações, diagnóstico, tempo, dados detalhados e render sob demanda |
| Gateway | API-native BYOK, Agent-native via ferramentas oficiais, Local-native e roteamento |
| SDK / CLI / IPC | Interfaces de primeira classe, comandos compactos, descoberta progressiva, MCP opcional |
| Build / Plugins | Exportação independente da IA de desenvolvimento e extensão opcional |

## Contratos fundamentais
- Projeto versionado é fonte de verdade; índices e memória são derivados. Identidades de entidade e recurso persistentes; instância runtime tem ID separado.
- Queries tipadas com projeção, filtros, limites, paginação e revisão; metadados de binários, não dumps.
- Commands tipados e validados, precondições de revisão, permissões, transações, diffs, undo e eventos pós-commit. UI e agentes usam a mesma API.
- Estado experimental isolado: durante playtest salvar somente alterações explicitamente aprovadas, nunca toda a simulação.
- Point & Fix: seleção → pacote de evidência → reprodução → patch isolado → teste → aprovação → persistência seletiva.
- Agentes externos podem operar via CLI/SDK/skills sem API adicional quando seu plano e fornecedor permitirem; integração embutida depende de interfaces oficiais. Nenhuma extração de credenciais.
- Modelos generativos locais são opção condicionada à licença e hardware; ferramentas manuais e procedurais não dependem de modelos pagos.
- Orçamento, auditoria, consentimento, isolamento e validação em todas as operações. Runtime exportado não exige LLM.

## Stack candidata, não decidida
Rust, wgpu, Bevy ECS, Rapier, WGSL, SQLite, Python, Lua ou TypeScript, glTF/OpenUSD e ONNX Runtime. ADR e POC antes de adotar. Reutilizar bibliotecas maduras não descaracteriza as funções nativas. Estudar Godot/Blender e documentação de Unity/Roblox; engenharia reversa apenas quando autorizada.

## Gates
F0 decisões e ferramentas; F1 núcleo e CLI; F2 runtime headless e arena; F3 editor e playtest; F4 conexão de agentes e Point & Fix completo; F5 recursos nativos; F6 MOBA vertical slice e benchmark; F7 multiplayer, colaboração e exportação; F8 extensão e maturidade profissional. Fases são orientações; dependências por issue prevalecem. Nenhuma estimativa de prazo foi validada.
