import json
from pathlib import Path

state_path = Path('/opt/data/obsidian-vault/DeshChinta/watch-state.json')
state = json.loads(state_path.read_text(encoding='utf-8'))
now = '2026-11-29T12:16:48+00:00'
base = '/opt/data/obsidian-vault/DeshChinta/research/2026-11-29'

state['last_run_completed_at'] = now
state['run_status'] = 'complete_with_external_evidence_gaps'
state['last_successful_global_cutoff'] = None
state['global_cutoff_note'] = ('No complete source-stream cutoff established; relevance-ranked multilingual search is not exhaustive. '
                               'Cyber official-text extraction and RMG gazette coverage remain partial; per-source event cutoffs only.')
state['next_scan_overlap_days'] = 7

for event in state.get('events', []):
    event['reported_this_run'] = False

# Update the continuing RMG wage-board event instead of duplicating the underlying event.
for event in state.get('events', []):
    if event.get('id') == 'bd-2026-11-01-rmg-wage-board-formed':
        event.update({
            'latest_report_date': '2026-11-26',
            'source_ids': [10, 11, 12, 13, 14, 17],
            'source_ledger': f'{base}/citation-ledger.json',
            'decision': 'MAKE process-and-pay-slip explainer after gazette refresh',
            'evidence': 'MEDIUM-HIGH for board vote and grades; PARTIAL for legally operative notification and payroll impact',
            'public_interest': 10,
            'reported_this_run': True,
            'update': 'Board voted 4-2 on 25 Nov for Tk17,000 Grade-4 minimum; Tk18,000 was the final worker-representative vote; gazette components and implementation remain release gates.'
        })
        break

new_events = [
    {
        'id': 'bd-2026-11-23-cyber-protection-amendment-rights-warning',
        'event_date': '2026-11-23',
        'latest_report_date': '2026-11-23',
        'category': ['law', 'governance', 'civil rights', 'institutions'],
        'source_ids': [2, 3, 19],
        'source_ledger': f'{base}/citation-ledger.json',
        'decision': 'MAKE procedure-first explainer after official-text/legal refresh',
        'evidence': 'MEDIUM-HIGH; official draft captured but machine text unsafe, post-consultation text unknown',
        'public_interest': 10,
        'reported_this_run': True
    },
    {
        'id': 'bd-2026-11-25-ustr-section301-bangladesh-proposed-18',
        'event_date': '2026-11-25',
        'latest_report_date': '2026-11-26',
        'category': ['economy', 'international relations', 'public policy', 'civil rights'],
        'source_ids': [5, 6, 7, 8, 9, 16, 20],
        'source_ledger': f'{base}/citation-ledger.json',
        'decision': 'MAKE proposal-to-customs negotiation-clock explainer after docket refresh',
        'evidence': 'HIGH for USTR determination/proposal and dates; MEDIUM for impact forecast',
        'public_interest': 9,
        'reported_this_run': True
    }
]
existing_ids = {e.get('id') for e in state.get('events', [])}
for e in new_events:
    if e['id'] not in existing_ids:
        state.setdefault('events', []).append(e)

coverage = state.setdefault('source_coverage', {})
coverage['Cyber_Protection_Amendment_Nov2026'] = {
    'status': 'PARTIAL',
    'checked_at': now,
    'event_cutoff': '2026-11-23',
    'complete_stream_cutoff': None,
    'attempted_routes': ['ICT Division PDF direct download', 'web extraction', 'local PDF text extraction', 'Amnesty', 'Daily Star'],
    'missing': 'Safely machine-readable official Bangla text and any post-consultation final draft/bill.',
    'release_impact': 'No clause-level graphic or claim without visual Bangla legal review; label as draft.',
    'next_trigger': 'Post-consultation text, bill publication, or next scheduled run.',
    'note': 'Official PDF downloaded; extractor cross-page mismatch was quarantined and the PDF text layer required OCR/visual review.'
}
coverage['RMG_wage_board_25Nov2026'] = {
    'status': 'PARTIAL',
    'checked_at': now,
    'event_cutoff': '2026-11-26',
    'complete_stream_cutoff': None,
    'attempted_routes': ['Labour ministry/wage-board attributed reporting', 'TBS', 'Prothom Alo', 'Daily Star', 'official gazette search', 'Labour Act section 140'],
    'missing': 'Draft/final Gazette, pay-component table, objection record, first payroll compliance and verified incident records.',
    'release_impact': 'Process explainer allowed; do not call Tk17,000 legally operative or cash-in-hand without the Gazette.',
    'next_trigger': 'Draft/final Gazette, objection decision, or first revised payroll.'
}
coverage['RMG_wage_board_23Nov'] = {
    'status': 'COMPLETE',
    'checked_at': now,
    'event_cutoff': '2026-11-25',
    'note': 'The previously NOT_YET_DUE employer proposal/outcome occurred; the board voted 4-2 for Tk17,000. Gazette/implementation are tracked separately.'
}
coverage['USTR_Section301_Bangladesh_25Nov2026'] = {
    'status': 'COMPLETE',
    'checked_at': now,
    'event_cutoff': '2026-11-25',
    'complete_stream_cutoff': None,
    'attempted_routes': ['USTR press release', 'Bangladesh Federal Register prepublication notice', 'USTR Bangladesh report', 'Bangladesh official response reporting'],
    'missing': 'Final action, final tariff rate/effective date, product exemptions, Bangladesh docket submission and measured incidence.',
    'release_impact': 'Report only determination and proposal; no claim that new duty is in force.',
    'next_trigger': 'Bangladesh submission, 5 Jan comment deadline, 25 Jan hearing, or final action.',
    'future_process_state': 'NOT_YET_DUE'
}
coverage['competitor'] = {
    'status': 'metadata_complete_no_new_content_due',
    'unique_entries': 30,
    'pagination': 'first_tab_only_no_continuation_requested',
    'exact_latest_upload_date_verified': False,
    'latest_video_id': 'KFykmXJB8Vo',
    'new_video_since_prior_run': False,
    'new_video_ids': [],
    'helper_status': 'not_repeated_for_unchanged_video; prior cloud-IP block retained as historical',
    'watch_page_status': 'prior substantial transcript capture remains latest content-level analysis',
    'current_retrieval_log': f'{base}/competitor/retrieval-log.md',
    'checked_at': now,
    'complete_stream_cutoff': None
}
coverage['Measles_29Nov2026'] = {
    'status': 'PARTIAL',
    'checked_at': now,
    'event_cutoff': '2026-11-29',
    'complete_stream_cutoff': None,
    'note': 'Material count update discovered but not selected under three-topic cap; direct daily bulletin and independent review remain gaps.',
    'next_trigger': 'Independent review, district denominator/service-capacity data, major policy change, or recording refresh.'
}
coverage['UP_election_dialogue_29Nov2026'] = {
    'status': 'NOT_YET_DUE',
    'checked_at': now,
    'cutoff': None,
    'note': 'Three-day party dialogue began at cutoff; complete outcomes were not yet due.',
    'next_trigger': 'After the dialogue concludes and official minutes/outcomes are available.'
}

state['deduplication'] = ('Selected new/update events: 23 Nov Amnesty intervention on the existing cyber draft; 25 Nov RMG wage-board outcome '
                          'as an update to the 1 Nov wage-board event; and 25 Nov USTR Section 301 determination/proposal. '
                          'Measles was a continuing count update and not selected; competitor had no new video ID.')

art = state.setdefault('artifacts', {})
art.update({
    'current_dossier': f'{base}/editorial-dossier-reviewed.md',
    'current_script_treatments': f'{base}/script-treatments-reviewed.md',
    'current_review': f'{base}/gpt-5.6-sol-review.md',
    'current_review_provenance': f'{base}/review-provenance.json',
    'current_acceptance_checklist': f'{base}/acceptance-checklist.md',
    'current_ledger': f'{base}/citation-ledger.json',
    'current_evidence_dir': f'{base}/evidence',
    'current_competitor_metadata': f'{base}/competitor/channel-metadata.json',
    'current_competitor_content': f'{base}/competitor/retrieval-log.md'
})

state['current_evaluation'] = {
    'status': 'COMPLETE',
    'requested': 'gpt-5.6-sol',
    'actual_model_verified': 'gpt-5.6-sol',
    'provider': 'openai-codex',
    'session_id': '20261129_121336_401d42',
    'exit_code': 0,
    'api_call_count': 1,
    'tool_call_count': 0,
    'billing_mode': 'subscription_included',
    'estimated_cost_usd': 0.0,
    'review_artifact': f'{base}/gpt-5.6-sol-review.md',
    'reviewed_dossier': f'{base}/editorial-dossier-reviewed.md',
    'reviewed_revision': f'{base}/script-treatments-reviewed.md',
    'reviewed_at': now,
    'scope': 'Independent desk review of supplied documents; no fresh source authentication or qualified legal/economic review'
}

state['acceptance_checklist_current'] = {
    'dossier_fields': {'status': 'COMPLETE', 'topics': 3, 'required_field_counts': 18},
    'source_evidence_citations': {'status': 'COMPLETE', 'dossier_verify_exit': 0, 'treatments_verify_exit': 0, 'evidence_gate': True, 'cited_sources_with_quotes': 17},
    'requested_evaluation': {'status': 'COMPLETE', 'session_id': '20261129_121336_401d42', 'verified_model': 'gpt-5.6-sol', 'exit_code': 0},
    'competitor_metadata': {'status': 'COMPLETE', 'unique_entries': 30, 'coverage': 'initial tab only', 'new_entries': 0},
    'competitor_content': {'status': 'NOT_YET_DUE', 'new_content_retrieved': False, 'reason': 'No new video ID; prior latest-video content analysis remains current.'},
    'ten_total_selected_reels': {'status': 'COMPLETE', 'total': 10, 'distribution': {'cyber': 4, 'wage': 3, 'tariff': 3}},
    'storage_verification': {'status': 'COMPLETE', 'artifact': f'{base}/acceptance-checklist.md'},
    'final_release_review': {'status': 'REQUIRES_HUMAN_REVIEW', 'missing': 'official-text/Gazette/docket refreshes, legal/trade review, responses, rights clearance and timed narration'},
    'cyber_official_text': {'status': 'PARTIAL', 'missing': 'safe clause-level official-text audit', 'release_impact': 'dated process explainer only'},
    'wage_gazette': {'status': 'PARTIAL', 'missing': 'operative Gazette and payroll evidence', 'release_impact': 'do not call cash-in-hand/final legal rate'},
    'tariff_final_action': {'status': 'NOT_YET_DUE', 'missing': 'final USTR action/effective date', 'release_impact': 'proposal framing only'}
}

history = state.setdefault('run_history', [])
history.append({
    'completed_at': now,
    'status': 'complete_with_external_evidence_gaps',
    'topics': [
        'bd-2026-11-23-cyber-protection-amendment-rights-warning',
        'bd-2026-11-01-rmg-wage-board-formed',
        'bd-2026-11-25-ustr-section301-bangladesh-proposed-18'
    ],
    'dossier': f'{base}/editorial-dossier-reviewed.md',
    'treatments': f'{base}/script-treatments-reviewed.md',
    'review_session': '20261129_121336_401d42'
})

state_path.write_text(json.dumps(state, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
print(f'updated {state_path}')
