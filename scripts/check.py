#!/usr/bin/env python3
"""infounder consistency check.

Verifies that the command router (SKILL.md), the command specs (references/commands/desk-*.md),
the alias list, the playbook links, the section references and the evidence-source keys agree.
Stdlib only (PyYAML is used for the frontmatter check if it is installed).

Usage:  python scripts/check.py          # exit code 1 if any ERROR
        python scripts/check.py -v       # also print INFO lines
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "SKILL.md"
COMMAND_FILE = ROOT / "commands" / "infounder.md"
REFS = ROOT / "references"
SPECS = REFS / "commands"
TEMPLATES = ROOT / "templates"
SOURCES = REFS / "sources.md"

LEGACY_FREE_TEXT = {"vendor"}  # old playbooks cite [mixed: vendor] as free text
EXTERNAL_SKILLS = {"unslop", "apple-design", "primer-skill", "dataviz", "security-review"}
SPEC_FIELDS = ["Use when", "Not for", "Inputs", "Method", "Output", "Guardrails", "Chains to", "Playbook"]
TAG_RE = re.compile(r"\[(strong|mixed|opinion|test)(?::\s*([^\]]+))?\]")
PURE_KEYS_RE = re.compile(r"^\s*[a-z][a-z0-9-]*(?:\s*,\s*[a-z][a-z0-9-]*)*\s*$")
# user-side paths that are documented but are not files in this repo
USER_SIDE = (".infounder/", "docs/")

errors, warnings, infos = [], [], []


def err(msg):
    errors.append(msg)


def warn(msg):
    warnings.append(msg)


def info(msg):
    infos.append(msg)


def read(p):
    return p.read_text(encoding="utf-8")


def strip_fences(text):
    return re.sub(r"```.*?```", "", text, flags=re.S)


# ---------------------------------------------------------------- frontmatter
def check_frontmatter(path):
    text = read(path)
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not m:
        err(f"{path.relative_to(ROOT)}: no frontmatter")
        return
    block = m.group(1)
    try:
        import yaml  # type: ignore
        try:
            data = yaml.safe_load(block)
            if "description" not in data:
                err(f"{path.name}: frontmatter has no description")
            elif len(str(data["description"])) > 1536:
                warn(f"{path.name}: description is {len(data['description'])} chars; listings may truncate at ~1,536")
        except Exception as e:  # YAML syntax error
            err(f"{path.relative_to(ROOT)}: frontmatter is not valid YAML ({str(e).splitlines()[0]})")
    except ImportError:
        for line in block.splitlines():
            if line.startswith("description:"):
                val = line[len("description:"):].strip()
                if not (val.startswith('"') or val.startswith("'") or val in (">", "|", ">-", "|-")) and ": " in val:
                    err(f"{path.relative_to(ROOT)}: unquoted description contains ': ' (invalid YAML)")


# --------------------------------------------------------------------- router
def parse_router():
    text = read(SKILL)
    router = {}  # command -> desk file name
    desk = None
    for line in text.splitlines():
        h = re.match(r"###\s+.*?—\s+`references/commands/(desk-[a-z]+\.md)`", line)
        if h:
            desk = h.group(1)
            continue
        if line.startswith("##") and not line.startswith("###"):
            desk = None
        if desk:
            r = re.match(r"\|\s*`([a-z0-9-]+)`\s*\|", line)
            if r:
                name = r.group(1)
                if name in router:
                    err(f"SKILL.md: command `{name}` listed twice in the router")
                router[name] = desk
    return router


def parse_specs():
    specs = {}  # command -> (desk file, body)
    for f in sorted(SPECS.glob("desk-*.md")):
        text = strip_fences(read(f))
        parts = re.split(r"(?m)^###\s+`([a-z0-9-]+)`.*$", text)
        # parts: [pre, name1, body1, name2, body2, ...]
        for i in range(1, len(parts), 2):
            name, body = parts[i], parts[i + 1]
            if name in specs:
                err(f"{f.name}: spec `{name}` defined twice (also in {specs[name][0]})")
            specs[name] = (f.name, body)
    return specs


def parse_aliases():
    text = read(SKILL)
    m = re.search(r"### Aliases.*?\n(.*?)(?=\n### |\n## )", text, re.S)
    if not m:
        err("SKILL.md: no '### Aliases' section")
        return {}
    aliases = {}
    for line in m.group(1).splitlines():
        for cmd, lst in re.findall(r"`([a-z0-9-]+)`:\s*([^·\n]+)", line):
            aliases.setdefault(cmd, [])
            aliases[cmd] += [a.strip() for a in lst.split(",") if a.strip()]
    return aliases


# ---------------------------------------------------------------------- links
def all_md_files():
    files = [ROOT / "README.md", SKILL, COMMAND_FILE]
    files += sorted(REFS.rglob("*.md"))
    files += sorted(TEMPLATES.glob("*.md"))
    return [f for f in files if f.exists()]


def resolve_md(name):
    """Find a backticked *.md name in the repo (by basename or relative path)."""
    cands = [ROOT / name, REFS / name, SPECS / name, TEMPLATES / name, ROOT / "commands" / name, ROOT / "references" / name]
    return any(c.exists() for c in cands)


def section_numbers(path):
    nums = set()
    for line in read(path).splitlines():
        m = re.match(r"#{2,4}\s+(?:§\s*)?([0-9]+[a-z]?|[A-Z])[.):\s]", line)
        if m:
            nums.add(m.group(1))
    return nums


def find_file(name):
    for c in (REFS / name, SPECS / name, ROOT / name, TEMPLATES / name):
        if c.exists():
            return c
    return None


def check_links():
    md_ref = re.compile(r"`((?:[A-Za-z0-9_.\-]+/)*[A-Za-z0-9_\-]+\.md)`(?:\s*§\s*([0-9]+[a-z]?|[A-Z])(?![A-Za-z0-9]))?")
    sec_cache = {}
    for f in all_md_files():
        text = strip_fences(read(f)) if f.name != "_schema.md" else read(f)
        rel = f.relative_to(ROOT)
        for m in md_ref.finditer(text):
            name, sec = m.group(1), m.group(2)
            if "*" in name or any(name.startswith(u) or ("/" + u) in name for u in USER_SIDE):
                continue
            if name.startswith("references/"):
                name_chk = name[len("references/"):]
            else:
                name_chk = name
            if name in ("desk-*.md",):
                continue
            if not resolve_md(name) and not resolve_md(name_chk):
                err(f"{rel}: references missing file `{name}`")
                continue
            if sec:
                target = find_file(Path(name_chk).name) or find_file(name_chk)
                if target is None:
                    continue
                if target not in sec_cache:
                    sec_cache[target] = section_numbers(target)
                if sec not in sec_cache[target]:
                    warn(f"{rel}: `{name}` §{sec} not found as a numbered heading")
    # template files referenced as templates/x.ext
    for f in all_md_files():
        for m in re.finditer(r"`templates/([A-Za-z0-9_.\-]+)`", read(f)):
            if not (TEMPLATES / m.group(1)).exists():
                err(f"{f.relative_to(ROOT)}: references missing template `templates/{m.group(1)}`")


# -------------------------------------------------------------------- sources
def ledger_keys():
    keys = set()
    for line in read(SOURCES).splitlines():
        m = re.match(r"\|\s*`([a-z][a-z0-9-]*)`\s*\|", line)
        if m:
            keys.add(m.group(1))
    return keys


def check_sources():
    keys = ledger_keys()
    used = set()
    for f in all_md_files():
        if f == SOURCES:
            continue
        rel = f.relative_to(ROOT)
        for m in TAG_RE.finditer(read(f)):
            body = m.group(2)
            if not body or not PURE_KEYS_RE.match(body):
                continue  # free-text/legacy citation, not a key list
            for k in [x.strip() for x in body.split(",")]:
                if k in LEGACY_FREE_TEXT:
                    continue
                used.add(k)
                if k not in keys:
                    err(f"{rel}: evidence tag cites unknown source key `{k}` (add it to references/sources.md)")
    for k in sorted(keys - used):
        info(f"sources.md: key `{k}` is not cited by any playbook")


# ----------------------------------------------------------------------- main
def route(word):
    """python scripts/check.py --route <word>: which command does this first word resolve to?"""
    router, specs, aliases = parse_router(), parse_specs(), parse_aliases()
    word = word.lower().lstrip("/")
    cmd = word if word in router else next((c for c, lst in aliases.items() if word in lst), None)
    if not cmd:
        print(f"{word!r}: no command or alias (the router would infer from the bottleneck, or run `ask` for a doubt)")
        return 1
    body = specs[cmd][1]
    play = re.search(r"(?m)^- \*\*Playbook:\*\*(.*)$", body)
    print(f"{word!r} -> {cmd}  [{router[cmd]}]  playbook:{play.group(1) if play else ' ?'}")
    return 0


def main():
    if "--route" in sys.argv:
        sys.exit(max(route(w) for w in sys.argv[sys.argv.index("--route") + 1:]) if len(sys.argv) > sys.argv.index("--route") + 1 else 1)
    verbose = "-v" in sys.argv
    for p in (SKILL, COMMAND_FILE):
        if p.exists():
            check_frontmatter(p)
        else:
            err(f"missing {p.relative_to(ROOT)}")

    # The harness substitutes positional tokens ($0, $1, ...) in a skill body with the command's arguments.
    for n, line in enumerate(read(SKILL).splitlines(), 1):
        if re.search(r"\$[0-9]", line):
            err(f"SKILL.md:{n}: contains a positional token like $0/$1 (it would be replaced by the user's arguments); write the amount in words")

    router = parse_router()
    specs = parse_specs()
    aliases = parse_aliases()

    if not router:
        err("SKILL.md: could not parse any commands from the router tables")
    for name, desk in router.items():
        if name not in specs:
            err(f"router lists `{name}` but no spec `### `{name}`` exists in references/commands/")
        elif specs[name][0] != desk:
            err(f"`{name}`: router says {desk} but the spec is in {specs[name][0]}")
    for name in specs:
        if name not in router:
            err(f"spec `{name}` ({specs[name][0]}) is not in the SKILL.md router")

    # spec completeness and chain validity
    commands = set(router)
    for name, (fname, body) in specs.items():
        for field in SPEC_FIELDS:
            if not re.search(rf"(?m)^- \*\*{re.escape(field)}(?: \([^)]*\))?:\*\*", body):
                err(f"{fname}: spec `{name}` is missing the '{field}' field")
        chain = re.search(r"(?m)^- \*\*Chains to:\*\*(.*)$", body)
        if chain:
            for tok in re.findall(r"`([a-z0-9-]+)`", chain.group(1)):
                if tok not in commands and tok not in EXTERNAL_SKILLS:
                    err(f"{fname}: spec `{name}` chains to unknown command `{tok}`")
        lines = len(body.strip().splitlines())
        if lines > 26:
            warn(f"{fname}: spec `{name}` is {lines} lines (target ~12-22; move depth into the playbook)")

    # aliases
    seen = {}
    for cmd, lst in aliases.items():
        if cmd not in commands:
            err(f"aliases: `{cmd}` is not a command")
        for a in lst:
            if a in commands and a != cmd:
                err(f"alias `{a}` (for `{cmd}`) collides with command `{a}`")
            if a in seen and seen[a] != cmd:
                err(f"alias `{a}` is used for both `{seen[a]}` and `{cmd}`")
            seen[a] = cmd
    for c in sorted(commands - set(aliases)):
        info(f"command `{c}` has no aliases")

    check_links()
    check_sources()

    # size
    size = SKILL.stat().st_size
    if size > 40_000:
        warn(f"SKILL.md is {size:,} bytes (always loaded); consider moving detail into a playbook")
    info(f"SKILL.md {size:,} bytes; {len(commands)} commands; {len(specs)} specs; {sum(len(v) for v in aliases.values())} aliases; {len(ledger_keys())} source keys")

    for e in errors:
        print("ERROR  ", e)
    for w in warnings:
        print("WARN   ", w)
    if verbose:
        for i in infos:
            print("INFO   ", i)
    else:
        print("INFO   ", infos[-1] if infos else "")
    print(f"\n{len(errors)} error(s), {len(warnings)} warning(s)")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
