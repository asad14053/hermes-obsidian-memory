import subprocess

S = "/opt/data/skills/research/grounded-citations/scripts/sources.py"
L = "/opt/data/obsidian-vault/DeshChinta/research/2026-12-06/citation-ledger.json"
E = "/opt/data/obsidian-vault/DeshChinta/research/2026-12-06/evidence"
C = "/opt/data/obsidian-vault/DeshChinta/research/2026-12-06/competitor"
quotes = [
    (1, "Transparency International Bangladesh (TIB) has expressed deep concern over the government's decision to empower executive magistrates with the authority to take cognisance of offences, make arrests, issue arrest warrants, and commit arrested persons to judicial custody", f"{E}/01-tib-executive-magistrates.md"),
    (2, "The High Court has temporarily blocked the government’s decision to empower executive magistrates with additional authority over criminal proceedings.", f"{E}/02-bdnews-hc-stay.md"),
    (3, "22. The State shall ensure the separation of the judiciary from the executive organs of the State.", f"{E}/03-constitution-art22.md"),
    (4, "116A. Subject to provisions of the Constitution, all persons employed in the judicial service and all magistrates shall be independent in the exercise of their judicial functions.", f"{E}/04-constitution-art116a.md"),
    (5, "Notwithstanding anything contained to the contrary in this section or elsewhere in this Code, the Government may, by an order specifying the reasons and period stated therein, empower any Executive Magistrate to take cognizance under clause (a), (b) or (c) or sub-section (1), of offences and the Executive Magistrate shall send it for trial to the court of competent jurisdiction.", f"{E}/05-crpc-190.md"),
    (6, "Notwithstanding anything contained in this section, the Government may require any Executive Magistrate to perform the functions of a Judicial Magistrate for a period to be determined in consultation with the High Court Division and during such period, the Magistrate shall not perform the functions of an Executive Magistrate.", f"{E}/06-crpc-11.md"),
    (7, "The BGB chief said three BGB members and one army personnel had been killed, while another BGB member and two chander gari drivers had been abducted.", f"{E}/07-dailystar-bgb-chief.md"),
    (8, "The bodies of the three Border Guard Bangladesh (BGB) personnel killed in a gunfight between security forces and the armed group Kuki-Chin National Front (KNF) in the remote Hatichharapara area along the Bandarban-Rangamati border bore multiple gunshot wounds to various parts of their bodies, including their hands, legs, chests and faces.", f"{E}/08-prothom-knf-autopsy.md"),
    (9, "but the government has not officially acknowledged them.", f"{E}/09-dailystar-hostages.md"),
    (10, "The attack occurred on December 3 near a tri-junction border pillar adjacent to India and Myanmar while BGB troops were guarding an under-construction border road by army sappers.", f"{E}/10-bss-defence-adviser.md"),
    (11, "An army member was killed in an exchange of fire between security forces and the Kuki-Chin National Front (KNF) at the Hatichhara Para border in Bandarban today, according to the Inter-Services Public Relations (ISPR).", f"{E}/17-dailystar-ispr-initial.md"),
    (13, "The total number of fatalities from confirmed measles and measles-like symptoms has, so far, reached 1,422 since March 15.", f"{E}/16-bss-measles-current.md"),
    (14, "The government plans to extend measles vaccination to children aged over five and is considering vaccinating women planning to conceive as the death toll from confirmed and suspected measles crossed 1,400 today (2 December).", f"{E}/12-tbs-measles-policy.md"),
    (15, "Bangladesh continues to respond to the outbreak of measles, with more than 1000 suspected measles cases reported daily.", f"{E}/13-who-epi-bulletin.md"),
    (16, "Declining vaccination coverage in recent years, delays in conducting the national measles-rubella follow-up campaign scheduled for 2024, and sustained disruptions to routine immunization services created a growing pool of susceptible children across the country, particularly infants and children under five years of age.", f"{E}/14-dghs-measles-guideline.md"),
    (17, '"channel_og_title": "Enayet Chowdhury", "ytInitialData_found": true, "ytInitialData_characters": 471824, "renderer_counts": { "videoRenderer": 0, "lockupViewModel": 30 }, "unique_count": 30', f"{C}/channel-metadata.json"),
    (18, '"date": "2026-12-06", "suspected24h": 1178, "confirmed24h": 75, "admitted24h": 1088, "recovered24h": 984, "suspectedDeath24h": 7, "confirmedDeath24h": 1, "suspectedCum": 273286, "confirmedCum": 27203', f"{E}/11-dghs-temporal.json"),
]
for source_id, text, source_file in quotes:
    proc = subprocess.run(["python3", S, "--ledger", L, "quote", str(source_id), "--text", text, "--from", source_file], text=True, capture_output=True)
    print(source_id, proc.returncode, proc.stdout.strip(), proc.stderr.strip())
    if proc.returncode:
        raise SystemExit(proc.returncode)
