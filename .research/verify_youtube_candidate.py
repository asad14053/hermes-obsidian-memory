from pathlib import Path
import json
import re

base = Path('/opt/data/obsidian-vault/02_Projects/ReelFactory')
paths = {
    'note': base / 'production-candidates/2026-12-13-ganges-treaty-clock.md',
    'overview': base / 'overview.md',
    'todo': base / 'todo-and-next-actions.md',
    'old': base / 'production-candidates/2026-12-12-gpt-6-3-astra-permission-boundary.md',
}
texts = {key: path.read_text(encoding='utf-8') for key, path in paths.items()}
required = [
    'TOPIC', 'CORE THESIS', 'VIEWER QUESTION', 'WHY NOW', '10-SECOND HOOK',
    '30-SECOND INTRO', 'STORY STRUCTURE', 'KEY EVIDENCE', 'PRIMARY SOURCES',
    'CLAIMS REQUIRING VERIFICATION', 'COUNTERARGUMENT / ALTERNATIVE VIEW',
    '8–12 MINUTE LONG-FORM OUTLINE', '45–60 SECOND SHORTS VERSION',
    '5 TITLE OPTIONS', '3 THUMBNAIL CONCEPTS', 'B-ROLL / IMAGE REQUIREMENTS',
    'WHAT WOULD MAKE THE VIDEO BORING', 'WHAT MAKES MY VERSION DIFFERENT',
    'VIRAL POTENTIAL', 'CREDIBILITY RISK',
]
missing = [heading for heading in required if f'## {heading}' not in texts['note']]

def section(text: str, start: str, end: str) -> str:
    return text.split(f'## {start}', 1)[1].split(f'## {end}', 1)[0]

checks = {
    'missing_sections': missing,
    'title_options': len(re.findall(r'^\d+\. ', section(texts['note'], '5 TITLE OPTIONS', '3 THUMBNAIL CONCEPTS'), re.M)),
    'thumbnail_concepts': len(re.findall(r'^\d+\. ', section(texts['note'], '3 THUMBNAIL CONCEPTS', 'B-ROLL / IMAGE REQUIREMENTS'), re.M)),
    'story_beats': len(re.findall(r'^\d+\. ', section(texts['note'], 'STORY STRUCTURE', 'KEY EVIDENCE'), re.M)),
    'score_rows': sum(1 for line in section(texts['note'], 'Candidate scorecard', 'TOPIC').splitlines() if line.startswith('| ') and 'Candidate' not in line and '---' not in line),
    'overview_current_new': texts['overview'].count('## Current production candidate\n\n- **[[02_Projects/ReelFactory/production-candidates/2026-12-13-ganges-treaty-clock'),
    'overview_old_backlog': texts['overview'].count('production-candidates/2026-12-12-gpt-6-3-astra-permission-boundary'),
    'todo_current_new': texts['todo'].count('## Current production candidate — Ganges treaty clock and 1 January operating rule'),
    'todo_old_backlog': texts['todo'].count('## Research backlog — GPT-6.3 Astra and the permission boundary'),
    'old_next_false': 'next_candidate: false' in texts['old'],
    'old_superseded': 'superseded_by: 2026-12-13-ganges-treaty-clock' in texts['old'],
    'sources_heading': '## Sources' in texts['note'],
    'evidence_quotes': texts['note'].count('> "'),
}
checks['all_ok'] = (
    not missing
    and checks['title_options'] == 5
    and checks['thumbnail_concepts'] == 3
    and checks['story_beats'] == 5
    and checks['score_rows'] == 7
    and checks['overview_current_new'] == 1
    and checks['overview_old_backlog'] == 1
    and checks['todo_current_new'] == 1
    and checks['todo_old_backlog'] == 1
    and checks['old_next_false']
    and checks['old_superseded']
    and checks['sources_heading']
    and checks['evidence_quotes'] >= 4
)
print(json.dumps(checks, ensure_ascii=False, indent=2))
raise SystemExit(0 if checks['all_ok'] else 1)
