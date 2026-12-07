import subprocess

S = '/opt/data/skills/research/grounded-citations/scripts/sources.py'
ledger = '/opt/data/obsidian-vault/DeshChinta/research/2026-11-29/citation-ledger.json'
base = '/opt/data/obsidian-vault/DeshChinta/research/2026-11-29'
quotes = [
    (2, 'New proposed amendments to Bangladesh’s laws on online speech would give authorities wide-ranging and arbitrary powers to police content and restrict the right to freedom of expression, Amnesty International said today.', f'{base}/evidence/02-amnesty-cyber-verified-excerpt.md'),
    (3, 'Under proposed Section 26A, spreading rumours or disinformation would carry up to five years’ imprisonment, a Tk 10 lakh fine, or both, down from 10 years and Tk 40 lakh in September’s draft.', f'{base}/evidence/03-dailystar-cyber.md'),
    (5, 'Today, United States Trade Representative Jamieson Greer determined under Section 301 of the Trade Act of 1974 that the acts, policies, and practices of 14 economies relating to structural excess capacity and production in manufacturing sectors are unreasonable and burden or restrict U.S. commerce, and are thus actionable under Section 301(b) of the Trade Act.', f'{base}/evidence/04-ustr-release.md'),
    (6, 'Bangladesh of up to 18 percent, net of existing Section 301 tariffs, with exemptions for certain goods identified below.', f'{base}/evidence/05-ustr-frn-full.txt'),
    (7, 'Bangladesh’s economy is heavily oriented towards, and dependent upon, exports in the RMG/apparel sector, the country’s largest export sector, which accounts for 85.1% of the country’s exports in 2023 and an estimated 11% of the country’s GDP in 2022.', f'{base}/evidence/06-ustr-report-full.txt'),
    (8, 'The new 18% is a ceiling that includes this 10%. It is not a separate 18% on top.', f'{base}/evidence/08-tbs-tariff.md'),
    (10, 'The Minimum Wage Board has finalised a new monthly minimum wage of Tk17,000 for ready-made garment workers after a vote, with four of its six members supporting the amount, following nearly 12 hours of discussions among all parties early today (25 November).', f'{base}/evidence/09-tbs-wage.md'),
    (11, 'Six board members cast their votes: the two workers’ representatives voted in favour of Tk 18,000, while the remaining four members voted for Tk 17,000—ultimately settling the minimum wage at Tk 17,000.', f'{base}/evidence/10-prothom-wage.md'),
    (12, 'While union leaders said they would have preferred a higher wage to offset rising inflation, owners warned that many factories could struggle to implement the new pay scale, with some facing closure.', f'{base}/evidence/11-dailystar-wage.md'),
    (13, 'The government has announced plans to regulate house rents and establish seven specialised hospitals in industrial areas for readymade garment (RMG) workers, alongside raising their minimum monthly wage from Tk12,500 to Tk17,000.', f'{base}/evidence/12-tbs-wage-pressconf.md'),
    (14, 'Today, 25 November 2026, the Wage Board in Bangladesh announced that the new minimum wage for garment workers has been set at 17,000 Tk.', f'{base}/evidence/13-ccc-wage.md'),
    (15, 'GTA 6 নিয়ে এত হাইপ যে কারণে', f'{base}/competitor/channel-metadata.json'),
    (16, 'State Minister for Foreign Affairs Humaiun Kobir today (26 November) said Bangladesh would negotiate with the United States over its proposed tariffs of up to 18% on Bangladeshi goods, arguing that there was scope to discuss provisions Dhaka considers unjustified.', f'{base}/evidence/14-tbs-tariff-response.md'),
    (17, '১৪০। (১) ধারা ১৩৯ এর অধীন মজুরী বোর্ডের সুপারিশ প্রাপ্ত হইবার পর সরকার, সরকারী গেজেটে প্রজ্ঞাপন দ্বারা, ঘোষণা করিতে পারিবে যে, মজুরী বোর্ড কর্তৃক বিভিন্ন শ্রমিকের জন্য সুপারিশকৃত নিম্নতম মজুরীর হার, প্রজ্ঞাপনে উলিস্নখিত ব্যতিক্রম সাপেক্ষে, উক্তরূপ শ্রমিকগণের জন্য নিম্নতম মজুরীর হার হইবে।', f'{base}/evidence/17-labour-act-section-140.md'),
    (19, '39. (1) Freedom of thought and conscience is guaranteed.', f'{base}/evidence/19-constitution-article-39.md'),
]
for sid, text, path in quotes:
    cp = subprocess.run(['python', S, '--ledger', ledger, 'quote', str(sid), '--text', text, '--from', path], text=True, capture_output=True)
    print(sid, cp.returncode, cp.stdout.strip(), cp.stderr.strip())
    if cp.returncode != 0:
        raise SystemExit(cp.returncode)
