# 01-mole-wage-board

Source: http://mole.gov.bd/pages/notices/%E0%A6%A8%E0%A6%BF%E0%A6%AE%E0%A7%8D%E0%A6%A8%E0%A6%A4%E0%A6%AE-%E0%A6%AE%E0%A6%9C%E0%A7%81%E0%A6%B0%E0%A7%80-%E0%A6%AC%E0%A7%8B%E0%A6%B0%E0%A7%8D%E0%A6%A1-%E0%A6%97%E0%A6%A0%E0%A6%A8-%E0%A6%B8%E0%A6%82%E0%A6%95%E0%A7%8D%E0%A6%B0%E0%A6%BE%E0%A6%A8%E0%A7%8D%E0%A6%A4-%E0%A6%AA%E0%A7%8D%E0%A6%B0%E0%A6%9C%E0%A7%8D%E0%A6%9E%E0%A6%BE%E0%A6%AA%E0%A6%A8-4gzfe7-6ae73087ffd11fcb4be11691

html{
--color-primary-bg:#00A63E;
--color-primary-light:#2DAB5B;
--color-primary-dark:#008532;
--color-primary-text:#ffffff;
--color-secondary-bg:#DC2626;
--color-secondary-light:#FEF2F2;
--color-secondary-dark:#ED3131;
--color-secondary-text:#ffffff;
--color-normal-bg:#ffffff;
--color-normal-light:#f0f0f0;
--color-normal-dark:#e0e0e0;
--color-normal-text:#000000;
--color-dark-bg:#000000;
--color-dark-light:#202020;
--color-dark-dark:#404040;
--color-dark-text:#ffffff;
--color-success-bg:#28a745;
--color-success-text:#ffffff;
--color-danger-bg:#dc3545;
--color-danger-text:#dc3545;
--color-warning-bg:#FF6600;
--color-warning-text:#FF6600;
--color-info-bg:#17a2b8;
--color-info-text:#ffffff;
--color-link-normal:#1568b2;
--color-link-dark:#1b81dd;
--color-border-normal:#d0d0d0;
--color-border-dark:#909090;
--background-primary-image:url(/site-assets/images/bg.png);
--background-primary-repeat:repeat;
--background-primary-position:center center;
--background-primary-color:#ffffff;
--background-secondary-image:url(/site-assets/images/bg.png);
--background-secondary-repeat:repeat;
--background-secondary-position:center center;
--background-secondary-color:#ffffff;
--container-small:600px;
--container-medium:900px;
--container-large:1200px;
--spacing-small:8px;
--spacing-medium:16px;
--spacing-large:24px;
--radius-small:4px;
--radius-medium:8px;
--radius-large:16px;
--shadow-small:0px 2px 4px rgba(0, 0, 0, 0.1);
--shadow-medium:0px 4px 8px rgba(0, 0, 0, 0.1);
--shadow-large:0px 8px 16px rgba(0, 0, 0, 0.1);
--text-small:0.75rem;
--text-medium:0.9rem;
--text-large:1.25rem;
--font-heading-en:NotoSansBengali-Regular, sans-serif;
--font-heading-bn:NotoSansBengali-Regular, sans-serif;
--font-primary-en:NotoSansBengali-Regular, sans-serif;
--font-primary-bn:NotoSansBengali-Regular, sans-serif;
--font-secondary-en:NotoSansBengali-Regular, sans-serif;
--font-secondary-bn:NotoSansBengali-Regular, sans-serif;
--typography-h1-font-family:var(--font-heading);
--typography-h1-font-weight:700;
--typography-h1-font-size:32px;
--typography-h1-line-height:1.2;
--typography-h2-font-family:var(--font-heading);
--typography-h2-font-weight:700;
--typography-h2-font-size:28px;
--typography-h2-line-height:1.2;
--typography-h3-font-family:var(--font-heading);
--typography-h3-font-weight:600;
--typography-h3-font-size:24px;
--typography-h3-line-height:1.5;
--typography-h4-font-family:var(--font-heading);
--typography-h4-font-weight:500;
--typography-h4-font-size:20px;
--typography-h4-line-height:1.5;
--typography-h5-font-family:var(--font-heading);
--typography-h5-font-weight:500;
--typography-h5-font-size:18px;
--typography-h5-line-height:1.5;
--typography-h6-font-family:var(--font-heading);
--typography-h6-font-weight:400;
--typography-h6-font-size:16px;
--typography-h6-line-height:1.5;
--typography-body-font-family:var(--font-primary);
--typography-body-font-weight:400;
--typography-body-font-size:14px;
--typography-body-line-height:1.2;
--typography-p-font-family:var(--font-primary);
--typography-p-font-weight:400;
--typography-p-font-size:14px;
--typography-p-line-height:1.2;
--typography-a-font-family:var(--font-secondary);
--typography-a-font-weight:400;
--typography-a-font-size:14px;
--typography-a-line-height:1.2;
}
html,html[lang="en"]{
--font-heading:NotoSansBengali-Regular, sans-serif;
--font-primary:NotoSansBengali-Regular, sans-serif;
--font-secondary:NotoSansBengali-Regular, sans-serif;
}
html[lang="bn"]{
--font-heading:NotoSansBengali-Regular, sans-serif;
--font-primary:NotoSansBengali-Regular, sans-serif;
--font-secondary:NotoSansBengali-Regular, sans-serif;
}

/* ===== CONTAINER ===== */
body{overflow-x:hidden;}
.col{flex:0 0 auto;}
.container-row,.widget-container-row{
  --col-gutter-x: var(--spacing-medium);
  --col-gutter-y:0;
  /*
  --col-gutter-y: var(--spacing-medium);
  */
  display:flex;
  flex-wrap:wrap;
  margin-top:calc(-1 * var(--col-gutter-y));
  margin-right:calc(-.5 * var(--col-gutter-x));
  margin-left:calc(-.5 * var(--col-gutter-x))
  /*
  width:calc(100% + var(--col-gutter-x));
  margin-top:calc(-1 * var(--col-gutter-y));
  margin-left:calc(-1 * var(--col-gutter-x));
  */
}
.container-row>*,.widget-container-row>*{
  box-sizing:border-box;
  flex-shrink:0;
  width:100%;
  max-width:100%;
  padding-right:calc(var(--col-gutter-x) * .5);
  padding-left:calc(var(--col-gutter-x) * .5);
  margin-top:var(--col-gutter-y)
  /*
  width:calc(100% - var(--col-gutter-x));
  max-width:calc(100% - var(--col-gutter-x));
  margin-top:var(--col-gutter-y);
  margin-left:var(--col-gutter-x);
  */
}

@media (min-width:600px) {
  .container-col-1{width:8.3333%;}
  .container-col-2{width:16.666%;}
  .container-col-3{width:25%;}
  .container-col-4{width:33.333%;}
  .container-col-5{width:41.666%;}
  .container-col-6{width:50%;}
  .container-col-7{width:58.333%;}
  .container-col-8{width:66.666%;}
  .container-col-9{width:75%;}
  .container-col-10{width:83.333%;}
  .container-col-11{width:91.666%;}
  .container-col-12{width:100%;}
}
window.plausible = window.plausible || function() { (window.plausible.q = window.plausible.q || []).push(arguments) }
/* END */
নিম্নতম মজুরী বোর্ড গঠন সংক্রান্ত প্রজ্ঞাপন | নোটিশ | শ্রম ও কর্মসংস্থান মন্ত্রণালয়
বাংলাদেশ জাতীয় তথ্য বাতায়ন
অফিসের ধরণ নির্বাচন করুন
স্বায়ত্তশাসিত
মন্ত্রণালয়
মন্ত্রণালয় বিভাগ
অধিদপ্তর
কর্পোরেশন
কমিশন
কোম্পানি
কর্তৃপক্ষ/অথরিটি
এজেন্সী
কাউন্সিল
ট্রাস্ট
জাদুঘর
ফাউন্ডেশন
একাডেমি
দপ্তর/সংস্থা
বোর্ড
ইনস্টিটিউট
ফেডারেশন
ব্যুরো
এডুকেশন বোর্ড
ব্যাংক / বীমা / আর্থিক প্রতিষ্ঠান
বিভাগীয় পোর্টাল
জেলা পোর্টাল
পৌরসভা পোর্টাল
উপজেলা পোর্টাল
ইউনিয়ন পোর্টাল
রেজাল্ট
প্রকল্প/কর্মসূচী
বিদেশী দূতাবাস/মিশন
জেলা পরিষদ পোর্টাল
সিটি কর্পোরেশন পোর্টাল
প্রশিক্ষণ
শিক্ষা প্রতিষ্ঠান
সরকারি মাঠ পর্যায়ের অফিস
অন্যান্য
দেখুন
অনুসন্ধান
English
শ্রম ও কর্মসংস্থান মন্ত্রণালয়
গণপ্রজাতন্ত্রী বাংলাদেশ সরকার
মেনু নির্বাচন করুন
মন্ত্রণালয় পরিচিতি
মন্ত্রণালয় পরিচিতি
ইতিহাস
এলোকেশন অব বিজনেস
মিশন ও ভিশন
মন্ত্রী
প্রাক্তন মন্ত্রীগণের তালিকা
সচিব
প্রাক্তন সচিবগণের তালিকা
সাংগঠনিক কাঠামো
মাননীয় প্রতিমন্ত্রী
জনবল
জনবল
কর্মকর্তাবৃন্দ
কর্মবন্টন
তথ্য প্রদানকারী কর্মকর্তা
অভিযোগ নিষ্পত্তি কর্মকর্তা
আপিল কর্মকর্তা
ফোকাল পয়েন্ট কর্মকর্তাগণ
মন্ত্রণালয়ের সেবাসমূহ
মন্ত্রণালয়ের সেবাসমূহ
সেবা প্রদান প্রতিশ্রুতি
অভ্যন্তরীণ ই-সেবাসমূহ
মন্ত্রণালয়ের কমিটিসমূহ
মন্ত্রণালয়ের কমিটিসমূহ
বিভিন্ন কমিটি
অধীনস্থ দপ্তর/সংস্থা
শ্রম অধিদপ্তর
কলকারখানা ও প্রতিষ্ঠান পরিদর্শন অধিদপ্তর
নিম্নতম মজুরী বোর্ড
শ্রম আপীল ট্রাইব্যুনাল
বাংলাদেশ শ্রমিক কল্যাণ ফাউন্ডেশন
কেন্দ্রীয় তহবিল
যোগাযোগ ও মতামত
যোগাযোগ
অফিসের ঠিকানা
অধীনস্থ দপ্তরের যোগাযোগ
ফেইসবুক
মতামত
আপনার জিজ্ঞাসা ও মতামত
খবর/ নোটিশ
খবর/ নোটিশ
নোটিশ / অফিস আদেশ / বদলী/ প্রজ্ঞাপন/ দরপত্র/ নিয়োগ বিজ্ঞপ্তি
সমাপ্ত
খবর
চলমান প্রকল্পসমূহ
গ্যালারী
ফটো গ্যালারী
ভিডিও গ্যালারী
মিডিয়া
ই -পার্টিসিপেশন
আরও
সংক্ষিপ্ত
এই কনটেন্টটি শেয়ার করতে ক্লিক করুন
আপনার মতামত প্রদান করুন
আপনার মতামত প্রদান করুন
আপনার নাম
নাম অবশ্যই দিতে হবে
আপনার ইমেইল
সঠিক ইমেইল দিন
আপনার যোগাযোগ নম্বর
সঠিক ফোন নম্বর দিন (যেমন 017XXXXXXXX)
আপনার মতামত
মতামত কমপক্ষে ২০ অক্ষরের হতে হবে
Attachment (jpg, jpeg, png, pdf • max 2 MB)
Invalid file. Allowed: JPG, JPEG, PNG, PDF up to 2MB
জমা দিন
কনটেন্টটি শেষ হাল-নাগাদ করা হয়েছে: রবিবার, ১ নভেম্বর, ২০২৬ এ ০৬:২৯ PM
নিম্নতম মজুরী বোর্ড গঠন সংক্রান্ত প্রজ্ঞাপন
কন্টেন্ট: নোটিশ
প্রকাশের তারিখ: ০১-১১-২০২৬
আর্কাইভ তারিখ: ৩০-১১-২০২৬
নিম্নতম মজুরী বোর্ড গঠন সংক্রান্ত প্রজ্ঞাপন
ফাইল ১
ফাইল ২
ফাইল প্রিভিউ ওয়েব ব্রাউজারে সমর্থিত নয়
ফাইল ১
ডাউনলোড করুন
ফাইল প্রিভিউ ওয়েব ব্রাউজারে সমর্থিত নয়
ফাইল ২
ডাউনলোড করুন
এই কনটেন্টটি শেয়ার করতে ক্লিক করুন
আপনার মতামত প্রদান করুন
আপনার মতামত প্রদান করুন
আপনার নাম
নাম অবশ্যই দিতে হবে
আপনার ইমেইল
সঠিক ইমেইল দিন
আপনার যোগাযোগ নম্বর
সঠিক ফোন নম্বর দিন (যেমন 017XXXXXXXX)
আপনার মতামত
মতামত কমপক্ষে ২০ অক্ষরের হতে হবে
Attachment (jpg, jpeg, png, pdf • max 2 MB)
Invalid file. Allowed: JPG, JPEG, PNG, PDF up to 2MB
জমা দিন
এক্সেসিবিলিটি
ফন্ট বৃদ্ধি
ফন্ট হ্রাস
মনোক্রোম
ইনভার্ট
বড় কার্সর
লিঙ্ক হাইলাইট
শিরোনাম হাইলাইট
পড়ার গাইড
রিসেট
স্ক্রিন রিডার ডাউনলোড করুন
কন্টেন্টে চলে যান
এক্সেসিবিলিটি মেনুতে যান
এই ওয়েবসাইটে প্রকাশিত সকল তথ্য সংশ্লিষ্ট দপ্তর কর্তৃক নিয়মিত হালনাগাদ করা হয়। তথ্যের যথার্থতা, নির্ভুলতা ও নির্ভরযোগ্যতা নিশ্চিত করতে সংশ্লিষ্ট দপ্তর সর্বদা সচেষ্ট।
গোপনীয়তার নীতিমালা
সাইট ম্যাপ
যোগাযোগ
ব্যবহারের শর্তাবলি
সচরাচর জিজ্ঞাস্য
সাইটটি শেষ হাল-নাগাদ করা হয়েছে: রবিবার, ১৫ নভেম্বর, ২০২৬ এ ১০:৫৭:০৮
পরিকল্পনা এবং বাস্তবায়ন: মন্ত্রিপরিষদ বিভাগ, এটুআই, বিসিসি, ডিওআইসিটি ও বেসিস।
কারিগরি সহায়তা
const _window=window; const _document=document;
