#!/usr/bin/env python3
"""Provision the BrAInt GitHub Projects board using the owner's official gh session.
Run from any folder: python scripts/setup-project.py
Requires recent GitHub CLI, Python 3, and project + repo authorization.
Re-running reuses the named project, fields, labels and milestones. Existing
status/field values and milestones are preserved. No issue is created or closed.
"""
import json
import re
import subprocess
import time

OWNER = "ViniciusCesarSena"
REPO = OWNER + "/BrAInt"
TITLE = "BrAInt — Development"
STAGES = ["Backlog", "Ready", "In Progress", "Review", "Validation", "Blocked", "Done"]
PHASES = ["F0 Pesquisa e governança", "F1 Core e interfaces", "F2 Engine e runtime",
          "F3 Studio e playtest", "F4 IA e Colony", "F5 Forge e criação nativa",
          "F6 Autonomia e validação", "F7 Produção e distribuição", "F8 Expansão profissional"]

def gh(*args, data=None, parse=False, mutation=False):
    result = subprocess.run(["gh", *map(str, args)], input=json.dumps(data) if data is not None else None,
                            text=True, encoding="utf-8", capture_output=True)
    if result.returncode:
        raise RuntimeError("gh " + " ".join(map(str, args[:3])) + ": " + result.stderr.strip())
    if mutation:
        time.sleep(1.1)
    return json.loads(result.stdout) if parse else result.stdout.strip()

def gql(query, variables, mutation=False):
    obj = gh("api", "graphql", "--input", "-", data={"query": query, "variables": variables},
             parse=True, mutation=mutation)
    if obj.get("errors"):
        raise RuntimeError(str(obj["errors"]))
    return obj["data"]

def field_value(project, item, field, *, option=None, value=None):
    args = ["project", "item-edit", "--project-id", project, "--id", item, "--field-id", field]
    args += ["--single-select-option-id", option] if option else ["--text", value]
    gh(*args, mutation=True)

def main():
    login = gh("api", "user", "--jq", ".login")
    if login.casefold() != OWNER.casefold():
        raise RuntimeError("Wrong GitHub account: " + login)
    issues = gh("issue", "list", "--repo", REPO, "--state", "all", "--limit", "200",
                "--json", "number,title,body,url,state,labels,milestone", parse=True)
    canonical = []
    for i in issues:
        m = re.match(r"^\[BR-(\d{3})\]", i["title"])
        if not m:
            continue
        ident = int(m.group(1))
        if not 1 <= ident <= 100 or i["number"] != (ident if ident <= 40 else ident + 4):
            continue
        metadata = {}
        for key in ("Fase", "Prioridade", "Área"):
            found = re.search(r"^- " + key + r": (.+)$", i["body"], re.M)
            if not found:
                raise RuntimeError("Missing " + key + " on " + i["title"])
            metadata[key] = found.group(1).strip()
        canonical.append((ident, i, metadata))
    if sorted(x[0] for x in canonical) != list(range(1, 101)):
        raise RuntimeError("Expected 100 unique canonical backlog issues; check docs/backlog.md")
    projects = gh("project", "list", "--owner", OWNER, "--limit", "100", "--format", "json", parse=True)["projects"]
    matching = [p for p in projects if p["title"] == TITLE]
    if len(matching) > 1:
        raise RuntimeError("More than one matching project; resolve ambiguity first")
    created = not matching
    if matching:
        p = matching[0]
    else:
        p = gh("project", "create", "--owner", OWNER, "--title", TITLE, "--format", "json",
               parse=True, mutation=True)
    num, pid = str(p["number"]), p["id"]
    print("Project:", p.get("url"), flush=True)
    gh("project", "link", num, "--owner", OWNER, "--repo", REPO, mutation=True)
    def fields():
        return {f["name"]: f for f in gh("project", "field-list", num, "--owner", OWNER,
                                            "--limit", "100", "--format", "json", parse=True)["fields"]}
    fs = fields()
    status = fs["Status"]
    # Preserve existing option IDs and values; append only missing columns.
    existing = gql("""query($id:ID!){node(id:$id){... on ProjectV2SingleSelectField{
        options{id name color description}}}}""", {"id": status["id"]})["node"]["options"]
    if created and any(o["name"] == "Todo" for o in existing):
        existing = [dict(o, name="Backlog") if o["name"] == "Todo" else o for o in existing]
    names = {o["name"] for o in existing}
    missing = [s for s in STAGES if s not in names]
    if missing or created:
        colors = {"Backlog":"GRAY", "Ready":"BLUE", "In Progress":"YELLOW",
                  "Review":"PURPLE", "Validation":"ORANGE", "Blocked":"RED", "Done":"GREEN"}
        opts = existing + [{"name": s, "color": colors[s], "description": ""} for s in missing]
        if created:
            opts.sort(key=lambda o: STAGES.index(o["name"]) if o["name"] in STAGES else len(STAGES))
        gql("""mutation($id:ID!,$opts:[ProjectV2SingleSelectFieldOptionInput!]!){
            updateProjectV2Field(input:{fieldId:$id,singleSelectOptions:$opts}){
              projectV2Field{... on ProjectV2SingleSelectField{id}}}}""",
            {"id": status["id"], "opts": opts}, mutation=True)
    for name, options in [("Fase", [f"F{x}" for x in range(9)]),
                          ("Prioridade", ["P0","P1","P2"])]:
        if name not in fs:
            gh("project", "field-create", num, "--owner", OWNER, "--name", name,
               "--data-type", "SINGLE_SELECT", "--single-select-options", ",".join(options),
               mutation=True)
    if "Área" not in fs:
        gh("project", "field-create", num, "--owner", OWNER, "--name", "Área",
           "--data-type", "TEXT", mutation=True)
    fs = fields()
    views = gql("""query($id:ID!){node(id:$id){... on ProjectV2{
       views(first:100){nodes{name layout}}}}}""", {"id":pid})["node"]["views"]["nodes"]
    if not any(v["name"] == "Kanban" and v["layout"] == "BOARD_LAYOUT" for v in views):
        gql("""mutation($id:ID!){createProjectV2View(input:{projectId:$id,
             name:"Kanban",layout:BOARD_LAYOUT}){projectV2View{id}}}""",
            {"id":pid}, mutation=True)
    # Actual repository metadata. Keep unrelated labels and existing milestones.
    labels = {l["name"] for l in gh("label", "list", "--repo", REPO, "--limit", "200",
                                   "--json", "name", parse=True)}
    desired = {}
    for _, _, m in canonical:
        desired["phase:" + m["Fase"]] = "1D76DB"
        desired["priority:" + m["Prioridade"]] = {"P0":"B91C1C","P1":"D97706","P2":"6B7280"}[m["Prioridade"]]
        desired["area:" + m["Área"]] = "5319E7"
    for name, color in desired.items():
        if name not in labels:
            gh("label", "create", name, "--repo", REPO, "--color", color, mutation=True)
    milestones = {m["title"]:m["number"] for m in gh("api",
                  "repos/" + REPO + "/milestones?state=all&per_page=100", parse=True)}
    for title in PHASES:
        if title not in milestones:
            m = gh("api", "--method", "POST", "repos/" + REPO + "/milestones",
                   "--input", "-", data={"title": title}, parse=True, mutation=True)
            milestones[title] = m["number"]
    existing_items = gh("project", "item-list", num, "--owner", OWNER, "--limit", "500",
                        "--format", "json", parse=True)["items"]
    by_url = {x.get("content", {}).get("url"):x for x in existing_items if x.get("content")}
    for ident, i, m in sorted(canonical):
        url = i["url"]
        item = by_url.get(url)
        is_new = item is None
        if is_new:
            item = gh("project", "item-add", num, "--owner", OWNER, "--url", url,
                      "--format", "json", parse=True, mutation=True)
        itemid = item["id"]
        # Query real field values so interrupted runs never reset progress.
        current = gql("""query($id:ID!){node(id:$id){... on ProjectV2Item{
             fieldValues(first:100){nodes{
               ... on ProjectV2ItemFieldSingleSelectValue{name field{... on ProjectV2SingleSelectField{name}}}
               ... on ProjectV2ItemFieldTextValue{text field{... on ProjectV2Field{name}}}
             }}}}}""", {"id":itemid})["node"]["fieldValues"]["nodes"]
        filled = {v.get("field", {}).get("name"):v.get("name") or v.get("text") for v in current if v and v.get("field")}
        values = {"Status": "Done" if i["state"]=="CLOSED" else ("Ready" if ident==1 else "Backlog"),
                  "Fase":m["Fase"], "Prioridade":m["Prioridade"], "Área":m["Área"]}
        for name, value in values.items():
            if filled.get(name) and not (name == "Status" and is_new):
                continue
            f = fs[name]
            if name == "Área":
                field_value(pid,itemid,f["id"],value=value)
            else:
                opt = next(o["id"] for o in f["options"] if o["name"] == value)
                field_value(pid,itemid,f["id"],option=opt)
        tags = ["phase:"+m["Fase"],"priority:"+m["Prioridade"],"area:"+m["Área"]]
        old = {x["name"] for x in i["labels"]}
        args = ["issue","edit",str(i["number"]),"--repo",REPO]
        for label in tags:
            if label not in old:
                args += ["--add-label",label]
        if not i["milestone"]:
            args += ["--milestone", PHASES[int(m["Fase"][1:])]]
        if len(args)>5:
            gh(*args,mutation=True)
        print(f"BR-{ident:03d} #{i['number']} verified/configured",flush=True)
    print("Completed: 100 canonical issues. Open the Kanban view:", p.get("url"), flush=True)

if __name__ == "__main__":
    main()
