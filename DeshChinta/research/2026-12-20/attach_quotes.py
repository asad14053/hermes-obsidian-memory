import subprocess
from pathlib import Path

S='/opt/data/skills/research/grounded-citations/scripts/sources.py'
L='/opt/data/obsidian-vault/DeshChinta/research/2026-12-20/citation-ledger.json'
B=Path('/opt/data/obsidian-vault/DeshChinta/research/2026-12-20/evidence')
quotes=[
(61,"The death toll from clashes between law enforcement agencies and activists of the activities-banned Awami League and its affiliated organisations at Baraitala in Gopalganj's Muksudpur and Tekerhat in Madaripur's Rajoir has risen to seven today (19 December).",B/'01-police-are-not-a-political-force-must-remain-neutral-igp-the-business-.md'),
(62,"The law enforcement agencies acted in self-defence and in accordance with the law following armed attacks on them,",B/'02-govt-takes-tough-stance-over-gopalganj-rajoir-violence-home-minister-n.md'),
(62,"It was not possible to determine who had been killed by whose gunfire before receiving the post-mortem reports.",B/'02-govt-takes-tough-stance-over-gopalganj-rajoir-violence-home-minister-n.md'),
(66,"While Ms. Hasina has claimed that 11 people were killed in clashes that started on Saturday (December 19, 2026), the Bangladesh government has pegged the toll so far at eight.",B/'06-hasina-accuses-bangladesh-government-of-massacre-warns-of-retaliation.md'),
(121,"In the dispersal of assemblies that are unlawful but non-violent, law enforcement officials shall avoid the use of force or, where that is not practicable, shall restrict such force to the minimum extent necessary.",B/'29-basic-principles-use-force-and-firearms-law-enforcement.md'),
(67,"The government has revised the boundaries of three wildlife sanctuaries in the Sundarbans, reducing their combined area by 21,300 hectares to 296,650.08 hectares.",B/'07-govt-redefines-sundarbans-wildlife-sanctuary-boundaries-others.md'),
(68,"Chief Conservator of Forests at the Forest Department Md Amir Hossain Chowdhury said that although 21,300 hectares in the Sharankhola Range of the Sundarbans had been removed from sanctuary coverage, the area would continue to enjoy legal protection as a reserved forest.",B/'08-govt-reduces-extent-of-wildlife-sanctuaries-in-the-sundarbans.md'),
(69,"At a time when the world’s largest mangrove forest needs stronger conservation and expanded protected areas, the government has removed 21,300 hectares of forest in the Sundarbans from sanctuary protection without disclosing any survey or scientific assessment to justify the decision.",B/'09-govt-shrinks-sundarbans-sanctuary-blind.md'),
(70,"According to the notification issued by the Ministry of Environment, Forest and Climate Change on 13 December 2026, the combined area of the three wildlife sanctuaries (Sundarbans East, Sundarbans West and Sundarbans South) has been reduced from 317,950.08 hectares to 296,650.08 hectares.",B/'10-can-the-sundarbans-afford-less-protection.md'),
(93,"তবে শর্ত থাকে যে, এইরূপ ঘোষণার পূর্বে সংশ্লিষ্ট এলাকার উপর নির্ভরশীল জনগোষ্ঠীর মতামত গ্রহণ করিতে হইবে।",B/'wildlife_s18.txt'),
(122,"The World Heritage property is comprised of three wildlife sanctuaries which form the core breeding area of a number of species of endangered wildlife.",B/'30-the-sundarbans-unesco-world-heritage-centre.md'),
(72,"Padma Bank is set to be shut down, with the process of winding up the bank likely to take at least a year, Bangladesh Bank spokesperson Arief Hossain Khan confirmed today (20 December).",B/'12-padma-bank-to-be-shut-down-liquidation-process-to-take-at-least-a-year.md'),
(73,"The appointment marks preparations for liquidation rather than a formal winding-up order",B/'13-administrator-to-liquidate-padma-bank.md'),
(123,"Bangladesh Bank has dissolved the board of directors of private-sector Padma Bank and appointed its Executive Director Muksuduzzaman as administrator, while relieving the bank's managing director and chief executive officer (MD and CEO) of their duties.",B/'31-cenbank-dissolves-padma-bank-board-appoints-administrator-th.md'),
(124,"(ক) উক্ত তফসিলি ব্যাংকে একজন প্রশাসক নিয়োগ করা;",B/'bank_s15.txt'),
(125,"১৯। (১) বাংলাদেশ ব্যাংক, আশু সংশোধনমূলক ব্যবস্থার অধীন অথবা ধারা ১৪ অনুযায়ী রেজল্যুশনের অধীন তফসিলি ব্যাংকের জন্য একজন প্রশাসক নিয়োগ করিতে পারিবে যিনি বাংলাদেশ ব্যাংকের পক্ষে ও নির্দেশনায় কাজ করিবেন।",B/'bank_s19.txt'),
(127,"(২) উপ-ধারা (১) এ উল্লিখিত কোনো কারণে বাংলাদেশ ব্যাংক কোনো তফসিলি ব্যাংক অবসায়নের সিদ্ধান্ত গ্রহণ করিলে উহার লাইসেন্স বাতিলের পদক্ষেপ গ্রহণ করিবে।",B/'bank_s42.txt'),
(128,"৪৩। (১) ধারা ৪২ এর অধীন বাংলাদেশ ব্যাংক কর্তৃক কোনো তফসিলি ব্যাংকের লাইসেন্স বাতিল করা হইলে বাংলাদেশ ব্যাংক উক্ত তফসিলি ব্যাংকের অবসায়ন কার্যক্রম আরম্ভ করিবার জন্য হাইকোর্ট বিভাগে আবেদন করিবে।",B/'bank_s43.txt'),
(133,"২১। (১) প্রত্যেক সদস্য প্রতিষ্ঠানের প্রত্যেক আমানতকারীর জন্য সুরক্ষিত আমানতের সর্বোচ্চ সীমা হইবে ২ (দুই) লক্ষ টাকা।",B/'deposit_s21.txt'),
]
for sid,q,p in quotes[12:]:
    cp=subprocess.run(['python',S,'--ledger',L,'quote',str(sid),'--text',q,'--from',str(p)],capture_output=True,text=True)
    print(sid,cp.returncode,cp.stdout.strip() or cp.stderr.strip())
    if cp.returncode:
        raise SystemExit(cp.returncode)
