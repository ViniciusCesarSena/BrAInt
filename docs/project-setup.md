# Provisionamento do GitHub Projects

O conector de GitHub usado na preparação inicial permite criar issues e arquivos, mas não Projects, milestones e labels customizadas. O script versionado provisiona essas partes pela CLI oficial, usando a sessão autorizada do proprietário.

## Executar (Windows PowerShell, após instalar Git, Python 3 e GitHub CLI)
```powershell
gh auth login
gh auth refresh -s project
git clone https://github.com/ViniciusCesarSena/BrAInt.git
cd BrAInt
python scripts/setup-project.py
```

Se o repositório já estiver clonado, use git pull em vez de git clone. Se gh já estiver autenticado com a conta correta, não é necessário login novamente. Nunca compartilhe tokens de autenticação.

O script cria ou reutiliza BrAInt — Development, vincula ao repo, provisiona a view Kanban, campos e opções de status, labels e milestones, e adiciona as 100 issues canônicas. O projeto mantém a visibilidade padrão/atual, sem tornar público automaticamente. As duplicatas #41–#44 ficam fora. Se interrompido, reexecutar após resolver o erro; valores preenchidos de cards existentes não devem ser resetados. Não execute duas instâncias simultaneamente.

## Verificar após executar
- Projeto vinculado e aba Kanban com 100 cards canônicos.
- BR-001 Ready, demais Backlog na configuração inicial.
- Colunas Status: Backlog, Ready, In Progress, Review, Validation, Blocked, Done.
- Campos Fase, Prioridade, Área; labels phase:, priority:, area:; nove milestones.
- Verificar se a view agrupa por Status. Se necessário, selecione Group by > Status no GitHub.
- Verificar regras automáticas de movimentação do projeto para não marcar Done antes de revisão.
- Configurar branch protection/rulesets e CI no BR-005; estas proteções ainda não estão ativas por este script.

O script foi preparado a partir das interfaces documentadas do GitHub CLI e GraphQL; a execução real não foi validada nesta sessão, pois não há CLI autenticada disponível aqui. Não trate o quadro como criado antes de executar e conferir os resultados.
