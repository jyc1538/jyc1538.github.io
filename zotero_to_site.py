"""Generate literature pages from Zotero SQLite database.

Usage: python zotero_to_site.py

Requires Zotero to be NOT running (or will copy the DB automatically).
"""

import sqlite3, json, re, sys, shutil
from pathlib import Path
from collections import defaultdict

sys.stdout.reconfigure(encoding='utf-8')

ZOTERO_DB = Path('C:/Users/a1538/Zotero/zotero.sqlite')
OUTPUT_DIR = Path('D:/my-website')
TEMP_DB = OUTPUT_DIR / 'zotero_copy.sqlite'
DOCS_DIR = OUTPUT_DIR / 'docs' / 'reading'

# ─────────────────────────────────────────────────────
# STEP 0: Copy DB to avoid lock
# ─────────────────────────────────────────────────────
def get_db():
    if ZOTERO_DB.exists():
        shutil.copy2(ZOTERO_DB, TEMP_DB)
    return sqlite3.connect(str(TEMP_DB))

# ─────────────────────────────────────────────────────
# STEP 1: Extract all papers from Zotero
# ─────────────────────────────────────────────────────
def extract_papers(db):
    """Get all journal articles + preprints with full metadata."""
    papers = []
    
    for itemType in (22, 31):  # journalArticle, preprint
        q = """
        SELECT it.itemID, it.key, it.dateAdded, f.fieldID, f.fieldName, idv.value
        FROM items it
        JOIN itemData id ON it.itemID = id.itemID
        JOIN itemDataValues idv ON id.valueID = idv.valueID
        JOIN fields f ON id.fieldID = f.fieldID
        WHERE it.itemTypeID = ?
        """
        raw = {}
        for itemID, key, dateAdded, fieldID, fieldName, value in db.execute(q, (itemType,)):
            if key not in raw:
                raw[key] = {'itemID': itemID, 'dateAdded': dateAdded, 'itemType': itemType}
            raw[key][fieldName] = value

        # Get authors
        for key in raw:
            q_auth = """
            SELECT ct.lastName, ct.firstName, cT.creatorType
            FROM items it
            JOIN itemCreators ic ON it.itemID = ic.itemID
            JOIN creators ct ON ic.creatorID = ct.creatorID
            JOIN creatorTypes cT ON ic.creatorTypeID = cT.creatorTypeID
            WHERE it.key = ?
            ORDER BY ic.orderIndex
            """
            authors = []
            for last, first, ctype in db.execute(q_auth, (key,)):
                if ctype == 'author':
                    name = f'{first} {last}'.strip() if first else last
                    authors.append(name)
            raw[key]['authors'] = authors

        # Get tags
        for key in raw:
            q_tags = """
            SELECT t.name FROM items it
            JOIN itemTags itg ON it.itemID = itg.itemID
            JOIN tags t ON itg.tagID = t.tagID
            WHERE it.key = ?
            """
            tags = [r[0] for r in db.execute(q_tags, (key,))]
            raw[key]['tags'] = tags

        # Get attachment (PDF path)
        for key in raw:
            q_att = """
            SELECT ia.path
            FROM items it
            JOIN itemAttachments ia ON it.itemID = ia.parentItemID
            WHERE it.key = ? AND ia.path IS NOT NULL
            LIMIT 1
            """
            row = db.execute(q_att, (key,)).fetchone()
            raw[key]['attachment'] = row[0] if row else None

        for key, data in raw.items():
            paper = {
                'zotero_key': key,
                'title': data.get('title', ''),
                'abstract': data.get('abstractNote', ''),
                'journal': data.get('publicationTitle', data.get('repository', '')),
                'date': data.get('date', ''),
                'year': extract_year(data.get('date', '')),
                'doi': data.get('DOI', ''),
                'url': data.get('url', ''),
                'volume': data.get('volume', ''),
                'issue': data.get('issue', ''),
                'pages': data.get('pages', ''),
                'authors': data.get('authors', []),
                'tags': data.get('tags', []),
                'attachment': data.get('attachment'),
                'item_type': 'preprint' if data['itemType'] == 31 else 'article',
            }
            papers.append(paper)

    return papers

def extract_year(date_str):
    m = re.search(r'(20\d{2})', date_str or '')
    return int(m.group(1)) if m else None

# ─────────────────────────────────────────────────────
# STEP 2: Classification
# ─────────────────────────────────────────────────────

NEMATODE_SUB = {
    'scn_resistance': 'SCN 抗性与机制',
    'nematode_effector': '线虫效应子与致病分子机制',
    'nematode_interaction': '线虫-植物互作与信号',
    'nematode_control': '线虫防治与管理',
    'nematode_other': '其他线虫研究',
}

NON_NEMATODE_SUB = {
    'plant_immunity': '植物免疫与抗病',
    'molecular_techniques': '分子生物学技术与方法',
    'plant_physiology': '植物生理与发育',
    'protein_cellular': '蛋白生化与细胞生物学',
    'microbiome_symbiosis': '微生物组与共生',
    'other': '其他',
}

# Keyword-based classification
def classify_paper(paper):
    text = (paper['title'] + ' ' + paper['abstract']).lower()
    tags_lower = [t.lower() for t in paper.get('tags', [])]

    nematode_kw = ['nematode', 'scn', 'cyst nematode', 'root-knot',
                   'heterodera', 'meloidogyne', 'globodera', 'rhg1',
                   'syncytia', 'giant cell']
    is_nematode = any(kw in text for kw in nematode_kw)

    if is_nematode:
        sub_kw = {
            'scn_resistance': ['scn', 'soybean cyst nematode', 'heterodera glycines', 'rhg1',
                              'gmshmt', 'gmsnap', 'hglac', 'aat', '-snap', 'soybean resistance'],
            'nematode_effector': ['effector', 'gland', 'feeding site', 'syncytia',
                                 'parasitism', 'virulence', 'stylet'],
            'nematode_interaction': ['signaling', 'defense', 'immune', 'host response',
                                    'penetration', 'migration', 'interaction'],
            'nematode_control': ['control', 'management', 'biocontrol', 'bacillus',
                                'nematicide', 'microbiome', 'microbiota'],
            'nematode_other': ['c. elegans', 'caenorhabditis', 'ampk', 'trpv'],
        }
        for sub, kws in sub_kw.items():
            if any(kw in text for kw in kws):
                return 'nematode', sub
        return 'nematode', 'nematode_other'
    else:
        sub_kw = {
            'plant_immunity': ['nlr', 'mapk', 'ros', 'hypersensitive', 'ptI', 'eti',
                              'pathogen resistance', 'autoimmune', 'immunity', 'defense'],
            'molecular_techniques': ['crispr', 'vigs', 'transformation', 'gene editing',
                                    'taqman', 'snp', 'genotyping', 'pcr', 'sequencing',
                                    'ancestral sequence reconstruction'],
            'plant_physiology': ['jasmonate', 'salicylic acid', 'della', 'jaz',
                                'transcription factor', 'hy5', 'hormone', 'photosynthesis',
                                'circadian', 'glutamate', 'calcium signal'],
            'protein_cellular': ['proteasome', 'ubiquitin', 'e3 ligase', 'autophagy',
                                'atg8', 'phase separation', 'condensate'],
            'microbiome_symbiosis': ['microbiome', 'rhizosphere', 'symbiosis',
                                     'rhizobia', 'nodulation'],
        }
        for sub, kws in sub_kw.items():
            if any(kw in text for kw in kws):
                return 'non_nematode', sub
        return 'non_nematode', 'other'

# ─────────────────────────────────────────────────────
# STEP 3: Generate Markdown
# ─────────────────────────────────────────────────────

def render_card(paper):
    """Render a single paper as a clean card."""
    lines = []
    
    # Title
    title = paper['title'] or 'Untitled'
    lines.append(f'### {title}')
    lines.append('')
    
    # Authors (abbreviated if many)
    authors = paper.get('authors', [])
    if authors:
        if len(authors) <= 8:
            auth_str = ', '.join(authors)
        else:
            auth_str = ', '.join(authors[:3]) + f', *et al.* ({len(authors)} authors)'
        lines.append(f'{auth_str}')
        lines.append('')
    
    # Journal info
    journal_parts = []
    if paper['journal']:
        journal_parts.append(f'**{paper["journal"]}**')
    if paper['year']:
        journal_parts.append(str(paper['year']))
    if paper['volume']:
        vol_info = paper['volume']
        if paper['issue']:
            vol_info += f'({paper["issue"]})'
        if paper['pages']:
            vol_info += f': {paper["pages"]}'
        journal_parts.append(vol_info)
    lines.append(' · '.join(journal_parts))
    lines.append('')

    # Abstract in collapsible
    abstract = paper.get('abstract', '')
    if abstract:
        lines.append(f'??? abstract "Abstract"')
        lines.append(f'    {abstract}')
        lines.append('')

    # Links
    links = []
    if paper['doi']:
        links.append(f'[:octicons-link-16: DOI](https://doi.org/{paper["doi"]})')
    if paper['url']:
        links.append(f'[:octicons-link-external-16: URL]({paper["url"]})')
    if paper.get('attachment'):
        att_path = paper['attachment']
        if att_path.startswith('storage:'):
            att_path = att_path[8:]
        full_path = f'file:///C:/Users/a1538/Zotero/storage/{att_path}'
        links.append(f'[:octicons-file-pdf-16: PDF]({full_path})')
    if paper['item_type'] == 'preprint':
        links.append('`preprint`')
    lines.append(' · '.join(links) if links else '')
    lines.append('')

    # Tags
    tags = paper.get('tags', [])
    if tags:
        tag_spans = [f'`{t}`' for t in tags[:8]]
        lines.append(' '.join(tag_spans))
        lines.append('')

    return '\n'.join(lines)


def generate_pages(papers, output_dir):
    DOCS_DIR.mkdir(parents=True, exist_ok=True)

    np = [p for p in papers if p['main_cat'] == 'nematode']
    nnp = [p for p in papers if p['main_cat'] == 'non_nematode']

    # Group by sub-category
    ns = defaultdict(list)
    nns = defaultdict(list)
    for p in np:
        ns[p['sub_cat']].append(p)
    for p in nnp:
        nns[p['sub_cat']].append(p)

    # Sort papers by year (newest first) within each group
    for group in [ns.values(), nns.values()]:
        for papers_list in group:
            papers_list.sort(key=lambda p: p.get('year') or 0, reverse=True)

    # ── index.md ──
    with open(DOCS_DIR / 'index.md', 'w', encoding='utf-8') as f:
        f.write('# 📚 已读文献\n\n')
        f.write('*数据来源：Zotero 本地数据库*\n\n')
        
        # Stats
        np_count = len(np)
        nnp_count = len(nnp)
        total = np_count + nnp_count
        
        # Top cards grid
        f.write('<div class="grid cards" markdown>\n\n')
        f.write(f'-   **📚 总计**\n\n    ---\n    **{total}** 篇文献\n\n')
        f.write(f'-   **🪱 线虫相关**\n\n    ---\n    **{np_count}** 篇\n\n')
        f.write(f'-   **🌱 非线虫相关**\n\n    ---\n    **{nnp_count}** 篇\n\n')
        f.write('</div>\n\n')

        # Category grid cards  
        f.write('## 线虫相关分类\n\n')
        f.write('<div class="grid cards" markdown>\n\n')
        for sub_key, label in NEMATODE_SUB.items():
            count = len(ns.get(sub_key, []))
            if count > 0:
                f.write(f'-   **{label}**\n\n    ---\n    {count} 篇 · [查看](nematode.md)\n\n')
        f.write('</div>\n\n')

        f.write('## 非线虫相关分类\n\n')
        f.write('<div class="grid cards" markdown>\n\n')
        for sub_key, label in NON_NEMATODE_SUB.items():
            count = len(nns.get(sub_key, []))
            if count > 0:
                f.write(f'-   **{label}**\n\n    ---\n    {count} 篇 · [查看](non_nematode.md)\n\n')
        f.write('</div>\n\n')

    # ── nematode.md ──
    with open(DOCS_DIR / 'nematode.md', 'w', encoding='utf-8') as f:
        f.write(f'# 🪱 线虫相关文献\n\n共 **{np_count}** 篇 · 按子分类排列\n\n---\n\n')
        
        for sub_key, label in NEMATODE_SUB.items():
            sub_papers = ns.get(sub_key, [])
            if not sub_papers:
                continue
            f.write(f'## {label}\n\n')
            f.write(f'*{len(sub_papers)} 篇*\n\n')
            for paper in sub_papers:
                f.write(render_card(paper))
                f.write('---\n\n')

    # ── non_nematode.md ──
    with open(DOCS_DIR / 'non_nematode.md', 'w', encoding='utf-8') as f:
        f.write(f'# 🌱 非线虫相关文献\n\n共 **{nnp_count}** 篇 · 按子分类排列\n\n---\n\n')
        
        for sub_key, label in NON_NEMATODE_SUB.items():
            sub_papers = nns.get(sub_key, [])
            if not sub_papers:
                continue
            f.write(f'## {label}\n\n')
            f.write(f'*{len(sub_papers)} 篇*\n\n')
            for paper in sub_papers:
                f.write(render_card(paper))
                f.write('---\n\n')

    print(f"  docs/reading/index.md")
    print(f"  docs/reading/nematode.md")
    print(f"  docs/reading/non_nematode.md")


# ─────────────────────────────────────────────────────
# MAIN
# ─────────────────────────────────────────────────────
def main():
    print("=" * 55)
    print("Reading Zotero database...")
    db = get_db()

    print("\nExtracting papers...")
    papers = extract_papers(db)
    db.close()
    print(f"  {len(papers)} papers extracted")

    print("\nClassifying...")
    for p in papers:
        p['main_cat'], p['sub_cat'] = classify_paper(p)

    np = sum(1 for p in papers if p['main_cat'] == 'nematode')
    nnp = sum(1 for p in papers if p['main_cat'] == 'non_nematode')
    print(f"  Nematode: {np} | Non-nematode: {nnp}")

    # Save JSON for reference
    json_path = OUTPUT_DIR / 'zotero_papers.json'
    with open(json_path, 'w', encoding='utf-8') as f:
        json.dump(papers, f, ensure_ascii=False, indent=2, default=str)
    print(f"  Data → zotero_papers.json ({json_path.stat().st_size} bytes)")

    print("\nGenerating pages...")
    generate_pages(papers, OUTPUT_DIR)

    # Clean up
    try:
        TEMP_DB.unlink()
    except:
        pass

    print("\nDone! Run: python -m mkdocs serve")


if __name__ == '__main__':
    main()
