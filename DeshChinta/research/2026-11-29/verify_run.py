import json
import re
import sqlite3
import subprocess
from pathlib import Path
from datetime import datetime, timezone

base = Path('/opt/data/obsidian-vault/DeshChinta/research/2026-11-29')
root = Path('/opt/data/obsidian-vault/DeshChinta')
ledger = base / 'citation-ledger.json'
sources_py = Path('/opt/data/skills/research/grounded-citations/scripts/sources.py')
required = [
    'editorial-dossier-draft.md', 'editorial-dossier-reviewed.md',
    'script-treatments-draft.md', 'script-treatments-reviewed.md',
    'review-input.txt', 'review-stdout.txt', 'review-stderr.txt', 'review-exit-code.txt',
    'gpt-5.6-sol-review.md', 'review-provenance.json', 'review-disposition.md',
    'acceptance-checklist.md', 'citation-ledger.json',
    'competitor/channel-metadata.json', 'competitor/channel-html-capture.html',
    'competitor/retrieval-log.md'
]
files = {p: {'exists': (base/p).exists(), 'bytes': (base/p).stat().st_size if (base/p).exists() else None} for p in required}

dossier = (base/'editorial-dossier-reviewed.md').read_text(encoding='utf-8')
treat = (base/'script-treatments-reviewed.md').read_text(encoding='utf-8')
review = (base/'review-stdout.txt').read_text(encoding='utf-8')
fields = ['TOPIC','WHAT HAPPENED','WHAT IS CONFIRMED','WHAT IS ALLEGED','WHAT IS DISPUTED','WHAT REMAINS UNKNOWN','WHY IT MATTERS','LEGAL / POLICY CONTEXT','HISTORICAL CONTEXT','PRIMARY SOURCES','RELIABLE SECONDARY SOURCES','QUESTIONS THAT REMAIN','POSSIBLE VIDEO THESIS','HOOK','PUBLIC INTEREST','VIRAL POTENTIAL','EVIDENCE QUALITY','ACTION']
field_counts = {f: len(re.findall(rf'^### {re.escape(f)}$', dossier, flags=re.M)) for f in fields}
reel_rows = re.findall(r'^\|\s*(\d+)\s*\|\s*(Cyber|Wage|Tariff)\s*\|', treat, flags=re.M)
reel_distribution = {}
for _, topic in reel_rows:
    reel_distribution[topic.lower()] = reel_distribution.get(topic.lower(), 0) + 1

def verify(path):
    cp = subprocess.run(['python', str(sources_py), '--ledger', str(ledger), 'verify', str(path), '--evidence'], text=True, capture_output=True)
    return {'exit_code': cp.returncode, 'stdout': cp.stdout.strip(), 'stderr': cp.stderr.strip()}

citation_verify = {
    'editorial-dossier-reviewed.md': verify(base/'editorial-dossier-reviewed.md'),
    'script-treatments-reviewed.md': verify(base/'script-treatments-reviewed.md'),
    'review-disposition.md': verify(base/'review-disposition.md')
}

meta = json.loads((base/'competitor/channel-metadata.json').read_text(encoding='utf-8'))
state = json.loads((root/'watch-state.json').read_text(encoding='utf-8'))
index = (root/'index.md').read_text(encoding='utf-8')
prov = json.loads((base/'review-provenance.json').read_text(encoding='utf-8'))
ledger_data = json.loads(ledger.read_text(encoding='utf-8'))
quoted_sources = sum(1 for s in ledger_data['sources'] if s.get('quotes'))

sid = '20261129_121336_401d42'
con = sqlite3.connect('/opt/data/state.db')
con.row_factory = sqlite3.Row
runtime_row = con.execute('select id,model,billing_provider,billing_base_url,billing_mode,api_call_count,tool_call_count,input_tokens,output_tokens,reasoning_tokens,estimated_cost_usd,cost_status,end_reason from sessions where id=?',(sid,)).fetchone()
runtime = dict(runtime_row) if runtime_row else None

review_words = len(re.findall(r"\b[\w’'-]+\b", review, flags=re.UNICODE))
checks = {
    'all_required_files_exist': all(v['exists'] for v in files.values()),
    'dossier_topics': len(re.findall(r'^## Topic \d+$', dossier, flags=re.M)),
    'all_field_counts_three': all(v == 3 for v in field_counts.values()),
    'treatments': len(re.findall(r'^## Treatment \d+ ', treat, flags=re.M)),
    'selected_reels': len(reel_rows),
    'reel_numbers_exact': [int(n) for n,_ in reel_rows] == list(range(1,11)),
    'reel_distribution': reel_distribution,
    'citation_all_exit_zero': all(v['exit_code'] == 0 for v in citation_verify.values()),
    'review_exit_code': (base/'review-exit-code.txt').read_text().strip(),
    'review_stdout_nonempty': bool(review.strip()),
    'review_word_count': review_words,
    'review_within_1200_words': review_words <= 1200,
    'runtime_session': runtime,
    'runtime_model_matches': runtime and runtime['model'] == 'gpt-5.6-sol' and runtime['billing_provider'] == 'openai-codex',
    'review_session_matches': prov.get('session_id') == sid,
    'competitor_unique_count': meta.get('unique_count'),
    'competitor_new_ids': [],
    'state_current_dossier': state.get('artifacts',{}).get('current_dossier'),
    'state_current_review_session': state.get('current_evaluation',{}).get('session_id'),
    'state_run_status': state.get('run_status'),
    'global_cutoff': state.get('last_successful_global_cutoff'),
    'index_updated': '2026-11-29/editorial-dossier-reviewed' in index,
    'quoted_sources': quoted_sources,
    'acceptance': state.get('acceptance_checklist_current')
}
complete = (
    checks['all_required_files_exist'] and checks['dossier_topics'] == 3 and
    checks['all_field_counts_three'] and checks['treatments'] == 3 and
    checks['selected_reels'] == 10 and checks['reel_numbers_exact'] and
    reel_distribution == {'cyber':4,'wage':3,'tariff':3} and
    checks['citation_all_exit_zero'] and checks['review_exit_code'] == '0' and
    checks['review_stdout_nonempty'] and checks['review_within_1200_words'] and
    checks['runtime_model_matches'] and checks['review_session_matches'] and
    checks['competitor_unique_count'] == 30 and checks['index_updated']
)
out = {
    'verified_at': datetime.now(timezone.utc).isoformat(),
    'files': files,
    'field_counts': field_counts,
    'citation_verify': citation_verify,
    **checks,
    'complete': bool(complete)
}
(base/'final-verification.json').write_text(json.dumps(out, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
print(json.dumps({'complete': complete, 'review_words': review_words, 'topics': checks['dossier_topics'], 'fields_ok': checks['all_field_counts_three'], 'treatments': checks['treatments'], 'reels': checks['selected_reels'], 'distribution': reel_distribution, 'citations_ok': checks['citation_all_exit_zero'], 'runtime_model_matches': checks['runtime_model_matches'], 'competitor_unique_count': checks['competitor_unique_count'], 'index_updated': checks['index_updated']}, ensure_ascii=False, indent=2))
if not complete:
    raise SystemExit(1)
