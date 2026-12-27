#!/usr/bin/env python3
"""Read-only pre-release integrity check for a Panas RPG CurseForge export.

Usage:
  python tools/audit_pack.py "Panas RPG 2.0.zip"
  python tools/audit_pack.py pack-folder --instance "...\\panas principal\\minecraft"

Never edits, removes, or repairs input files. Exit code 1 means a structural FAIL;
WARN findings require review but do not modify the package.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import zipfile
from pathlib import Path, PurePosixPath

DEV_FILE = re.compile(r"(^|/)[^/]*(?:\.bak(?:[-.]|$)|backup|preview|prototype|prototipo|mockup|source|fuente|revision|revisión|draft|\.old)[^/]*$", re.I)
ID_DECL = re.compile(r'^\s*id\s*:\s*"?([0-9A-Fa-f]{16})"?\s*$', re.M)
DEP_LIST = re.compile(r'\bdependencies\s*:\s*\[([^\]]*)\]', re.S)
HEX_ID = re.compile(r'"([0-9A-Fa-f]{16})"')
FUNCTION_CALL = re.compile(r'(?<![A-Za-z0-9_])function\s+([a-z0-9_.-]+):([a-z0-9_./-]+)', re.I)

class Pack:
    def __init__(self, path: Path):
        self.path = path
        self.files: dict[str, bytes] = {}
        self.archive = path.is_file()
        if self.archive:
            with zipfile.ZipFile(path) as zf:
                bad = zf.testzip()
                if bad:
                    raise ValueError(f"CRC dañado: {bad}")
                self.files = {n.replace('\\', '/'): zf.read(n) for n in zf.namelist() if not n.endswith('/')}
        elif path.is_dir():
            self.files = {p.relative_to(path).as_posix(): p.read_bytes() for p in path.rglob('*') if p.is_file()}
        else:
            raise FileNotFoundError(path)
        # CurseForge exports place game files below overrides/; source folders may also be unzipped.
        self.override_prefix = 'overrides/' if any(n.startswith('overrides/') for n in self.files) else ''
        self.logical = {n[len(self.override_prefix):] if self.override_prefix and n.startswith(self.override_prefix) else n: b
                        for n, b in self.files.items()}

    def get(self, rel: str) -> bytes | None:
        return self.logical.get(rel.replace('\\', '/'))


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('pack', type=Path, help='CurseForge ZIP or extracted export folder')
    ap.add_argument('--instance', type=Path, help='optional Minecraft root for hash comparison')
    args = ap.parse_args()
    try:
        pack = Pack(args.pack)
    except Exception as e:
        print(f'FAIL input: {e}')
        return 1

    fails: list[str] = []
    warns: list[str] = []
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    parsed_json = 0
    skipped_json = 0
    strict_prefixes = ("patchouli_books/", "config/paxi/datapacks/", "data/", "config/puffish_skills/")
    for name, data in pack.logical.items():
        if not name.lower().endswith(".json"):
            continue
        if name.lower() == "manifest.json" or name.lower().startswith(strict_prefixes):
            try:
                json.loads(data.decode("utf-8-sig"))
                parsed_json += 1
            except Exception as e:
                fails.append(f"JSON inválido {name}: {e}")
        else:
            # Many mod configs use HJSON/JSON5 or custom data despite their .json suffix.
            skipped_json += 1
    manifest = None
    for candidate in ('manifest.json', 'overrides/manifest.json'):
        raw = pack.files.get(candidate)
        if raw:
            try:
                manifest = json.loads(raw.decode('utf-8-sig'))
            except Exception as e:
                fails.append(f'manifest inválido: {e}')
            break
    if manifest is None:
        warns.append('No se encontró manifest.json en la raíz del export.')
    else:
        mc = manifest.get('minecraft', {})
        version = mc.get('version')
        loaders = [x.get('id', '') for x in mc.get('modLoaders', [])]
        forge = next((x for x in loaders if x.lower().startswith('forge-')), None)
        if version != '1.20.1':
            fails.append(f'Minecraft esperado 1.20.1; manifest declara {version!r}.')
        if not forge or not forge.startswith('forge-47.'):
            fails.append(f'No se encontró Forge 47.x; loaders={loaders!r}.')

    # FTB Quests: declared object IDs must be unique; dependency references must resolve.
    chapters = {n: b.decode('utf-8-sig', errors='replace') for n, b in pack.logical.items()
                if '/ftbquests/quests/chapters/' in ('/' + n.lower()) and n.lower().endswith('.snbt')}
    declared: dict[str, str] = {}
    deps: list[tuple[str, str]] = []
    for name, text in chapters.items():
        for match in ID_DECL.finditer(text):
            ident = match.group(1).upper()
            if ident in declared:
                fails.append(f'ID FTB duplicado {ident}: {declared[ident]} y {name}')
            else:
                declared[ident] = name
        for block in DEP_LIST.finditer(text):
            deps.extend((name, x.upper()) for x in HEX_ID.findall(block.group(1)))
    for name, ident in deps:
        if ident not in declared:
            fails.append(f'Dependencia FTB sin resolver {ident} en {name}')

    # Patchouli: each entry's category must exist in the same book.
    books = {}
    for name, raw in pack.logical.items():
        m = re.match(r'patchouli_books/([^/]+)/book\.json$', name, re.I)
        if m:
            books[m.group(1)] = {'categories': set(), 'entries': []}
    for name, raw in pack.logical.items():
        m = re.match(r'patchouli_books/([^/]+)/(?:[^/]+/)?categories/([^/]+)\.json$', name, re.I)
        if m and m.group(1) in books:
            books[m.group(1)]['categories'].add('patchouli:' + PurePosixPath(m.group(2)).stem)
    for name, raw in pack.logical.items():
        m = re.match(r'patchouli_books/([^/]+)/([^/]+)/entries/([^/]+)\.json$', name, re.I)
        if m and m.group(1) in books:
            try:
                obj = json.loads(raw.decode('utf-8-sig'))
                books[m.group(1)]['entries'].append((name, obj.get('category')))
            except Exception:
                pass
    for book, data in books.items():
        for name, category in data['entries']:
            if category not in data['categories']:
                fails.append(f'Categoría Patchouli inexistente {category!r} referida por {name}')

    # Paxi/datapacks: metadata and Panas-namespaced function calls.
    paxi_prefixes = set()
    for name in pack.logical:
        m = re.match(r'config/paxi/datapacks/([^/]+)/pack\.mcmeta$', name, re.I)
        if m:
            paxi_prefixes.add('config/paxi/datapacks/' + m.group(1) + '/')
    for prefix in paxi_prefixes:
        raw = pack.logical.get(prefix + 'pack.mcmeta')
        try:
            json.loads(raw.decode('utf-8-sig'))
        except Exception as e:
            fails.append(f'pack.mcmeta inválido {prefix}: {e}')
    for name, data in pack.logical.items():
        if not name.lower().endswith('.mcfunction') or not any(name.startswith(p) for p in paxi_prefixes):
            continue
        text = data.decode('utf-8-sig', errors='replace')
        current_prefix = next((p for p in paxi_prefixes if name.startswith(p)), '')
        for namespace, path in FUNCTION_CALL.findall(text):
            if namespace.lower() == 'panas':
                target = f'{current_prefix}data/{namespace}/functions/{path}.mcfunction'
                if target not in pack.logical:
                    fails.append(f'Función Panas sin resolver {namespace}:{path}, llamada desde {name}')

    # FancyMenu layouts use [source:local]/config/fancymenu/assets/... references.
    asset_root = "config/fancymenu/assets/"
    asset_names = {n.lower() for n in pack.logical if n.lower().startswith(asset_root)}
    asset_refs = set()
    for name, data in pack.logical.items():
        if not name.lower().startswith("config/fancymenu/") or not name.lower().endswith(".txt"):
            continue
        text = data.decode("utf-8-sig", errors="replace")
        for match in re.finditer(r"\[source:local\]/([^\"'\r\n]+?\.(?:png|jpe?g|webp))", text, re.I):
            ref = match.group(1).replace("\\\\", "/")
            target = (ref if ref.lower().startswith(asset_root) else asset_root + ref).lower()
            asset_refs.add(target)
            if target not in asset_names:
                fails.append(f"Asset de FancyMenu sin resolver {target}, referenciado por {name}")
    dev_files = [n for n in pack.logical if DEV_FILE.search(n) and ("config/fancymenu/" in n.lower() or "resourcepacks/" in n.lower())]
    if dev_files:
        warns.append(f'{len(dev_files)} archivo(s) de respaldo/vista previa dentro de recursos; revisar la lista antes del release.')
        for item in sorted(dev_files):
            print(f"DEVELOPMENT ASSET: {item}")
    if not chapters:
        warns.append('No se detectaron capítulos FTB Quests.')
    if not books:
        warns.append('No se detectaron libros Patchouli.')
    if not paxi_prefixes:
        warns.append('No se detectaron datapacks Paxi con pack.mcmeta.')

    jar_overrides = [n for n in pack.files if re.match(r'overrides/mods/.+\.jar$', n, re.I)]
    archive_hash = sha256(args.pack.read_bytes()) if args.pack.is_file() else None
    print(f'Pack: {args.pack}')
    if archive_hash:
        print(f'SHA256 ZIP: {archive_hash}')
    print(f'JSON estrictos válidos: {parsed_json}; JSON de configuración fuera del parser estricto: {skipped_json}')
    print(f'Proyectos en manifest: {len(manifest.get("files", [])) if manifest else "n/a"}; JAR overrides: {len(jar_overrides)}')
    print(f'Capítulos FTB: {len(chapters)}; IDs declarados: {len(declared)}; dependencias revisadas: {len(deps)}')
    print(f'Libros Patchouli: {len(books)}; categorías: {sum(len(x["categories"]) for x in books.values())}; entradas: {sum(len(x["entries"]) for x in books.values())}')
    print(f"Referencias locales de assets FancyMenu: {len(asset_refs)}")
    print(f'Datapacks Paxi: {len(paxi_prefixes)}; JAR override SHA256:')
    for name in sorted(jar_overrides):
        print(f'  {sha256(pack.files[name])}  {name}')

    if args.instance:
        root = args.instance
        matched = mismatched = missing = 0
        for name, data in pack.files.items():
            if not name.startswith('overrides/'):
                continue
            rel = Path(*PurePosixPath(name[len('overrides/'):]).parts)
            target = root / rel
            if not target.is_file():
                missing += 1
            elif sha256(target.read_bytes()) == sha256(data):
                matched += 1
            else:
                mismatched += 1
        print(f'Comparación con instancia: {matched} iguales; {mismatched} distintos; {missing} no presentes (revisar configs personales).')
        if mismatched or missing:
            warns.append('La comparación de overrides encontró diferencias; revisar la lista con una herramienta de diff antes de sincronizar.')

    for item in fails:
        print('FAIL:', item)
    for item in warns:
        print('WARN:', item)
    print(f'Resultado: {len(fails)} FAIL, {len(warns)} WARN')
    return 1 if fails else 0

if __name__ == '__main__':
    sys.exit(main())




