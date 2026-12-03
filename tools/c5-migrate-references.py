"""C5 path-only migration. Run once from repository root, then validate."""
import json, pathlib, posixpath, re, subprocess, urllib.parse
P=pathlib.Path
manifest=json.loads(P('tools/c5-path-map.json').read_text())
moves=manifest['moves']
reverse={v:k for k,v in moves.items()}
base=manifest['base']
old_paths=set(subprocess.check_output(['git','ls-tree','-r','--name-only',base],text=True).splitlines())
new_paths={moves.get(p,p) for p in old_paths}
new_paths.add('tools/c5-path-map.json')
old_dirs={posixpath.dirname(p) for p in old_paths}
new_dirs={posixpath.dirname(p) for p in new_paths}
for dirs in (old_dirs,new_dirs):
    dirs.update(a for p in list(dirs) for a in [posixpath.dirname(p),posixpath.dirname(posixpath.dirname(p))] if a)
dir_map={
 'docs':'Rules','docs/rules':'Rules','docs/foundation':'Rules/Foundation','docs/gm-support':'Resources/GM-Support',
 'docs/publications':'Publications','docs/manuscripts':'Publications','docs/manuscripts/core-rulebook':'Publications/Players-Handbook',
 'docs/manuscripts/core-rulebook/layout-suggestions':'Publications/Players-Handbook/Layout',
 'docs/sheets':'Resources/Character-Sheets','docs/archive':'Development/Archives','docs/audits':'Development/Audits',
 'docs/rules/audits':'Development/Audits/Rules','docs/roadmaps':'Development/Roadmaps','docs/licensing':'Development/Licensing',
 'docs/rules/characters':'Rules/Characters','docs/rules/core-rules':'Rules/Combat-and-Health',
 'docs/rules/world-systems':'Rules/World-Systems','docs/rules/publishing-and-tools':'Rules/Optional-and-Configuration',
 'lore':'History','lore/core':'History/Core','lore/history-expansion':'History','lore/history-expansion/expanding-history':'History',
 'notes':'Development','manuals':'Publications/Equipment-Compendium/Manuscript','images':'Resources/Artwork','marketing':'Development/Marketing'}
# Exact paths, not global substitution of directory names.
exact=re.compile('|'.join(re.escape(x) for x in sorted(moves,key=len,reverse=True)))
link_re=re.compile(r'(\]\()(<[^>\n]+>|[^)\s]+)(\))')
def relative_link(raw,old,new):
    bracket=raw.startswith('<') and raw.endswith('>')
    link=raw[1:-1] if bracket else raw
    if not link or link.startswith(('#','/')) or ':' in link: return raw
    path,sep,anchor=link.partition('#')
    decoded=urllib.parse.unquote(path)
    resolved=posixpath.normpath(posixpath.join(posixpath.dirname(old),decoded))
    if resolved in old_paths: dest=moves.get(resolved,resolved)
    elif resolved in old_dirs: dest=dir_map.get(resolved,resolved)
    elif posixpath.normpath(posixpath.join(posixpath.dirname(new),decoded)) in new_paths|new_dirs: return raw
    else: return raw
    rel=posixpath.relpath(dest,posixpath.dirname(new) or '.')
    if path.endswith('/'): rel+='/'
    if '%20' in path: rel=rel.replace(' ','%20')
    result=rel+sep+anchor
    return '<'+result+'>' if bracket else result
# Longest exact paths replaced only in non-link segments. Historical archive records remain evidence.
def migrate_doc(text,old,new):
    out=[]; last=0
    for m in link_re.finditer(text):
        out.append(exact.sub(lambda x:moves[x[0]],text[last:m.start()]))
        out.append(m[1]+relative_link(m[2],old,new)+m[3]);last=m.end()
    out.append(exact.sub(lambda x:moves[x[0]],text[last:]))
    return ''.join(out)
def replace_dirs(text):
    # Only syntactically delimited directory references. Split directories are handled explicitly for executable scans.
    for old,new in sorted(dir_map.items(),key=lambda x:-len(x[0])):
        text=text.replace("'"+old+"'","'"+new+"'").replace('"'+old+'"','"'+new+'"')
        text=text.replace("'"+old+"/'","'"+new+"/'").replace('"'+old+'/"','"'+new+'/"')
        text=text.replace("'../"+old+"/'","'../"+new+"/'")
        text=text.replace("'"+old+"/**'","'"+new+"/**'").replace('"'+old+'/**"','"'+new+'/**"')
    return text
changed=[]
def save(p,old,new):
    if new!=old:
        p.write_bytes(new.encode('utf-8'));changed.append(str(p))
for name in sorted(new_paths):
    p=P(name)
    if not p.is_file() or name.startswith(('Development/Archives/','dice-tray/')) or name=='tools/c5-path-map.json': continue
    if p.suffix.lower() not in ('.md','.mjs','.py','.yml','.yaml','.json','.html','.txt'): continue
    try: before=p.read_bytes().decode('utf-8')
    except UnicodeDecodeError: continue
    old=reverse.get(name,name)
    text=before
    if p.suffix=='.md':
        text=migrate_doc(text,old,name)
    elif p.suffix in ('.mjs','.py','.yml','.yaml','.json','.html'):
        text=exact.sub(lambda x:moves[x[0]],text)
    if name.startswith(('tests/','scripts/','tools/','.github/')) and p.suffix in ('.mjs','.py','.yml','.yaml'):
        # Older historical baseline lookup must stay at its original path.
        if name=='tools/occupation_review/validate.py':
            text=text.replace('{args.baseline}:Mechanics/Characters/OCCUPATION-INDEX.json','{args.baseline}:notes/OCCUPATION-INDEX.json')
        text=replace_dirs(text)
        if name=='tools/occupation_review/common.py':
            text=text.replace('NOTES = ROOT / "Development"','NOTES = ROOT / "Mechanics" / "Characters"')
            text=text.replace('(NOTES / "DESIGN-NOTES.md")','(ROOT / "Development" / "DESIGN-NOTES.md")')
        if name=='tools/occupation_review/checkpoint.py':
            text=text.replace('ROOT / "Development" / "OCCUPATION-REVIEW-CHECKPOINT.md"','ROOT / "Development" / "Audits" / "OCCUPATION-REVIEW-CHECKPOINT.md"')
        if name=='scripts/build-market-catalogue-r6.mjs':
            text=text.replace("'Development/'+name","'World/Equipment-and-Commerce/'+name")
            text=text.replace("'notes/'+name","'World/Equipment-and-Commerce/'+name")
        if name=='scripts/fv10-training-migration-scan.mjs':
            # Preserve the original scanned file set and archival classification rather than broadening scope.
            text=text.replace("const root=process.cwd();","const root=process.cwd();\nconst migration=JSON.parse(fs.readFileSync('tools/c5-path-map.json','utf8')).moves;\nconst previous=Object.fromEntries(Object.entries(migration).map(([a,b])=>[b,a]));")
            text=text.replace("const rel=path.relative(root,file).replaceAll(path.sep,'/');","const current=path.relative(root,file).replaceAll(path.sep,'/');const rel=previous[current]||current;")
            text=text.replace("['Development','Rules','Publications/Equipment-Compendium/Manuscript','dice-tray/src']","['History','Mechanics','Rules','World','Publications','Resources','Development','dice-tray/src']")
            text=re.sub(r"for\(const dir of \[[^\n]+\]\)walk\(path.join\(root,dir\)\);","for(const dir of ['History','Mechanics','Rules','World','Publications','Resources','Development','dice-tray/src'])walk(path.join(root,dir));",text)
        if name=='.github/workflows/handbook-readiness.yml':
            text=re.sub(r"roots=\[[^\n]+\]","roots=[Path('Rules'),Path('Mechanics'),Path('Resources/GM-Support'),Path('Publications')]",text)
            text=text.replace("if 'audits' not in p.parts","if 'audits' not in p.parts and 'Chapters' not in p.parts and 'Front-Matter' not in p.parts and 'Layout' not in p.parts and 'Manuscript' not in p.parts")
            text=text.replace("manuscript=Path('Publications/Players-Handbook')","manuscript=Path('Publications/Players-Handbook')")
            for o,n in moves.items():
                prefix='docs/manuscripts/core-rulebook/'
                if o.startswith(prefix): text=text.replace("'"+o[len(prefix):]+"'","'"+n.removeprefix('Publications/Players-Handbook/')+"'")
            text=text.replace("manuscript/'layout-suggestions'","manuscript/'Layout'")
            # Keep audit coverage and include the active navigation index.
        if name=='.github/workflows/h05-final-regression.yml':
            text=text.replace("root=pathlib.Path('History')","root=pathlib.Path('History')\n          def history_file(name):\n              matches=list(root.rglob(name))\n              assert len(matches)==1,name\n              return matches[0]")
            text=re.sub(r"\(root/('(?:08A-DEAD-ZONE-REGIONAL-FORMATION|02-NOTABLE-PEOPLE|00-MASTER-HISTORICAL-TIMELINE)\.md')\)",r"history_file(\1)",text)
            text=text.replace('(root/name).read_text()','history_file(name).read_text()')
        if name=='.github/workflows/canonical-gameplay-audit.yml':
            text=text.replace("('docs/rules/','docs/gm-support/','notes/')","('Rules/','Mechanics/','Resources/GM-Support/','Development/','World/','docs/rules/','docs/gm-support/','notes/')")
            text=text.replace("('Rules/','Resources/GM-Support/','Development/')","('Rules/','Mechanics/','Resources/GM-Support/','Development/','World/','docs/rules/','docs/gm-support/','notes/')")
        if name.endswith('handbook-publication-status-concordance.test.mjs'):
            # Assert the actual relocated relative links, preserving existence checks.
            text=text.replace(r'\.\.\/\.\.\/\.\.\/notes\/PLAYTEST-ISSUE-REGISTER\.md',r'Playtesting\/PLAYTEST-ISSUE-REGISTER\.md')
            text=text.replace(r'\.\.\/\.\.\/\.\.\/notes\/TRAINING-TIME-BALANCE-REVIEW-2026-11-26\.md',r'Playtesting\/TRAINING-TIME-BALANCE-REVIEW-2026-11-26\.md')
        if name.startswith('.github/workflows/') and 'paths:' in text:
            # Preserve trigger breadth for all redistributed former docs/notes/lore/manuals.
            lines=text.splitlines(keepends=True);out=[]
            for line in lines:
                if re.match(r'^\s+- [\'"](?:Rules|Development|History|Publications/Equipment-Compendium/Manuscript)/\*\*[\'"]\s*$',line):
                    indent=line[:len(line)-len(line.lstrip())]
                    for root in ('History','Mechanics','Rules','World','Publications','Resources','Development'):
                        entry=indent+"- '"+root+"/**'\n"
                        if entry not in out[-10:]:out.append(entry)
                else:out.append(line)
            text=''.join(out)
    if name=='README.md':
        text=re.sub(r'^Main is the canonical source.*$',"Main is the canonical source for tabletop rules, mechanics, approved decisions, setting history and publication source material. Start with [the rule index](Rules/README.md) and [the publication source index](Publications/README.md). The subject folders are History, Mechanics, Rules, World, Publications, Resources and Development. Technical directories remain at their established paths: data, scripts, tests, tools, .github and dice-tray. Historical archives are under Development/Archives; the previous directory layout is preserved on archive/pre-c5-layout-2026-12-03. See the [current authoring handoff](Development/HANDOFF-PROMPT.md).",text,flags=re.M)
    if name=='Rules/README.md':
        text=text.replace('the documents in \x60docs/rules/\x60','the documents in Rules and Mechanics').replace('The documents in \x60docs/rules/\x60','The documents in Rules and Mechanics').replace('under \x60docs/rules/\x60','in its owning Rules or Mechanics folder')
    if name=='Development/HANDOFF-PROMPT.md':
        text=text.replace('other publication specifications are in docs/publications/.','other publication specifications are in Publications/.')
    save(p,before,text)
# Source hashes are updated only after our deterministic reference-only relocation.
editor=P('data/visibility/h05-editorial-decisions.proposed.json')
before=editor.read_bytes().decode('utf-8')
d=json.loads(before);text=before
for item in d['documents']:
    p=item['path'];actual=subprocess.check_output(['git','hash-object',p],text=True).strip()
    if actual!=item['sourceBlob']:
        old=reverse.get(p,p)
        orig=subprocess.check_output(['git','show',base+':'+old]).decode('utf-8')
        assert P(p).read_bytes().decode('utf-8')==migrate_doc(orig,old,p),p
        assert len(orig.splitlines())==len(P(p).read_text().splitlines()),p
        text=text.replace('"sourceBlob": "'+item['sourceBlob']+'"','"sourceBlob": "'+actual+'"')
save(editor,before,text)
# Generate a simple master index of existing sources; no duplicate rules.
index=P('Publications/README.md')
lines=['# Publication source index','','Use the owning documents; file location does not confer approval. GM-only and mixed historical material must pass disclosure review before any player-facing use.','','- [Current rules index](../Rules/README.md)','- [Authoring handoff](../Development/HANDOFF-PROMPT.md)','- [Publication and artwork standards](../Resources/Publication-Standards/Approved-Book-Sizes.md)','- [History disclosure register](../data/visibility/h05-source-register.proposed.json)','','## Book specifications','']
for p in sorted(P('Publications').glob('*/*.md')):
    if p.parent.name=='Players-Handbook' and p.name!='CORE-RULEBOOK.md':continue
    if p.name=='README.md':continue
    rel=p.relative_to('Publications');lines.append(f'- [{p.parent.name.replace("-"," ")}]({rel})')
lines+=['','## Authoritative source folders','']
for folder in ('Rules','Mechanics','History','World','Resources','Development'):
    lines.append(f'- [{folder}](../{folder}/)')
lines+=['','## Player’s Handbook manuscript','','- [23-chapter outline](Players-Handbook/00-OUTLINE.md)','- [Chapters](Players-Handbook/Chapters/)','- [Front matter](Players-Handbook/Front-Matter/)','- [Layout guidance](Players-Handbook/Layout/)','']
index.write_text('\n'.join(lines),encoding='utf-8');changed.append(str(index))
print('C5 changed files:',len(changed))
for p in changed:print(p)
