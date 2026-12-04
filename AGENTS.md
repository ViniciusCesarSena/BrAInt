# Instruções obrigatórias para agentes (Codex, Claude Code, Antigravity e outros)

Leia somente este arquivo, a issue escolhida e os documentos relevantes. Não varra o repositório inteiro sem motivo. O mantenedor é o diretor criativo e aprova as decisões.

## Antes de alterar qualquer código
1. Identifique exatamente uma issue BR-NNN pelo índice docs/backlog.md. Confirme objetivo, dependências concluídas, critérios, riscos e estado Ready. Não assuma que uma issue aberta está autorizada.
2. Apresente plano curto: arquivos previstos, interfaces afetadas, testes, riscos e rollback. Aguarde aprovação humana para iniciar ou ampliar escopo.
3. Crie branch `feat/br-NNN-descricao`, `fix/br-NNN-descricao` ou `docs/br-NNN-descricao` a partir de main atualizada. Não trabalhe diretamente em main. Não misture tarefas. Se a issue exceder um PR pequeno, proponha filhas independentes com IDs e dependências.
4. Atualize o quadro para In Progress quando disponível. WIP: uma issue de implementação por agente; inicialmente uma por mantenedor, no máximo duas independentes com autorização.

## Durante a execução
- Preserve contratos tipados, IDs persistentes, transações, estado do projeto vs runtime, API/CLI/editor com mesma semântica.
- Priorize algoritmos determinísticos, consultas seletivas e diffs; não envie binários inteiros, segredos ou dados desnecessários a modelos.
- Ferramentas fundamentais funcionam sem plugins ou IA. APIs, agentes externos e inferência local são opções; respeite autenticação e termos oficiais. Não extraia tokens de login nem contorne limites.
- Não introduza dependência, licença, formato persistente, mudança arquitetural, gasto externo ou operação destrutiva sem autorização; proponha ADR.
- Teste primeiro casos de falha, regressão e rollback pertinentes. Não invente evidências, resultados de testes ou benchmarks.
- Preserve mudanças de outros agentes. Use revisão de estado, diffs e isolamento de branches. Nunca force push ou descarte trabalho alheio.
- Não inclua código proprietário obtido por engenharia reversa, ativos sem licença ou credenciais.

## Entrega
1. Execute testes, lint, build e validações pertinentes. Se não puder, informe exatamente o motivo e mantenha a issue fora de Done.
2. PR pequeno com referência à issue, resumo, diff de escopo, comandos e resultados reais, evidências visuais se necessárias, impacto e rollback. Use `Refs #N` até a revisão final; não fechar automaticamente sem aprovação.
3. Mova para Review, depois Validation; o humano aprova merge e conclusão. Só Done quando critérios atendidos, CI verde (quando existir), documentação atualizada e integração verificada.
4. Não faça merge, publicação ou gastos sem autorização. Registre pendências em novas issues, não as esconda no PR.

## Prioridade
P0 = requisito essencial à respectiva fase; P1 = importante; P2 = expansão. P0 não libera dependências nem significa fazer tudo já. Fases F0–F8; as issues são o backlog, não evidência de implementação.
