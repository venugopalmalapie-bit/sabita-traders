# Sabita Traders website – change log

Every change to the live site is recorded here, newest first. Each change is one git commit,
so any change can be undone. Before each batch a backup branch is pushed (`backup-YYYY-MM-DD-...`) pointing at the live version.

How to roll back (GitHub web): open the repo → Commits → pick the commit → "Revert".
Or restore a whole backup: repo → branch menu → pick the `backup-...` branch → Code → Download ZIP.

## 2027-01-02 – Past dates updated (1 Jan top-up, Ganjam mela window) + Krushi Odisha 2027 news (EN + OR)
- Approved by: Venu (2 Jan 2027, "go ahead make the changes, Approve for item 3 as well")
- Backup branch before change: `backup-2027-01-02-before-topup-mela-krushi`
- Checked on the FM-DBT portal on 2 Jan 2027: no new notice since 17 Dec 2026; Tractor.pdf (31 Oct 2026) and Modality 32566.pdf (25 Nov 2026) unchanged; the mela schedule still shows no dates for Ganjam (Berhampur, Bhanjanagar, Chhatrapur).
- `odisha-tractor-subsidy-2026-guide.html` + `or/`: 1 Jan top-up marked passed; next (and last listed) top-up 15 Jan 2027, 3 PM – quick answer, table and FAQ (+ FAQ schema); mela line now "three planned, dates not announced yet". "Facts checked" line not changed.
- `tractor-subsidy-not-eligible-odisha.html` + `or/`: next release 15 Jan 2027 – quick answer, section 2 and FAQ (+ schema).
- `farm-mechanisation-mela-ganjam-2026.html` + `or/`: quick answer and FAQ say the tentative Nov 2026 – Jan 2027 window; dated update note (2 Jan 2027) that no Ganjam dates are on the portal; top-up 15 Jan; meta/og/schema description without the passed months.
- `farmer-resources.html` + `or/`: two news items dated 2 Jan 2027 – Krushi Odisha 2027 (7–9 Jan, Janata Maidan, Chandrasekharpur, Bhubaneswar; letter No. 3937, 14 Dec 2026) and next tractor top-up 15 Jan; sources line updated. The "Anubhuti app" jump button, present only in the static copy, is now also in the template (it had been disappearing once the page script ran).
- `dateModified` 2027-01-02 on the six guide pages; `sitemap.xml` lastmod for the 8 URLs; `llms.txt`, `llms-full.txt` in step.
- The new Odia text has not yet had a native speaker's check.

## 2026-12-28 – Aska films page, Odia wording corrected (OR)
- Requested by: Venu (28 Dec 2026, "correct the odia page, its Aska and not Oscar"; "Review it properly, the Odia page")
- Backup branch before change: `backup-2026-12-28-before-aska-odia-wording`
- `or/aska-odia-films-john-deere-5050d.html`, plus the matching card on `or/blog.html` and `or/john-deere-dealer-aska.html`: Chrome's auto-translate read "ଆସ୍କାର" (of Aska) as "Oscar", so it now says "ଆସ୍କା (Aska) ର" or "ଆସ୍କା ଅଞ୍ଚଳର"; film names also in English letters; clearer sentence that both films are set in Aska; verb form, sugarcane-hauling wording and repeated heading corrected.
- Same page: the 22 block names now show Odia + English and are marked "do not translate" (auto-translate was turning Kukudakhandi into "Chicken pieces" and Polasara into "Bridge"); two unclear phrases reworded.
- The Odia has not yet had a native speaker's check.

## 2026-12-28 – Aska story-film page (EN + OR); films on Resources, blog and the Aska page
- Approved by: Venu (22 Dec 2026, "you have my yes for these": blog, playlist and website video embed; "embed on the resources section", not the home page). Go-live approved 27 Dec 2026 ("yes"). Published after both Aska films showed public on YouTube (28 Dec, 8:30 PM).
- Backup branch before change: `backup-2026-12-28-before-aska-film-page`
- New `aska-odia-films-john-deere-5050d.html` + `or/`: blog page for the Odia films Pherila Pua and Minara Calendar (John Deere 5050D), author M Krishna Reddy. Click-to-play YouTube players (youtube-nocookie, loads only on tap), BlogPosting + 2 VideoObject + FAQPage schema, WhatsApp test-drive form. No prices, no subsidy amount on the 5050D, doorstep service as "ask us on WhatsApp".
- `blog.html` + `or/`: new card at the top of Latest posts and a Blog schema entry.
- `farmer-resources.html` + `or/`: "Watch and learn" grid gets three of our own films (Mati Ra Raja under 5045D; Pherila Pua and Minara Calendar under 5050D), each linking to its film page.
- `john-deere-dealer-aska.html` + `or/`: new "Aska on film" section above the FAQ.
- New images: `images/pherila-pua-odia-film-john-deere-5050d*.webp`, `images/minara-calendar-odia-film-john-deere-5050d*.webp`, `images/og/aska-odia-films-john-deere-5050d.jpg` (from the approved YouTube thumbnails).
- `sitemap.xml` (2 new URLs, lastmod for edited pages), `llms.txt`, `llms-full.txt`.
- The new Odia text has not yet had a native speaker's check.
- Wording check before go-live (positive sentences only): one sentence shortened, EN + OR ("The real proof is in your neighbour’s field."). Odia header WhatsApp button now carries the film text.

## 2026-12-29 – New post: John Deere service by the hour meter (EN + OR)
- Approved by: Venu (28 Dec 2026, "Approve, publish Tue 29 Dec")
- Backup branch before change: `backup-2026-12-29-before-service-hours-post`
- New `john-deere-service-hours-schedule-ganjam.html` + `or/john-deere-service-hours-schedule-ganjam.html`: what is due at 10, 50, 100, 250 and 500 hours (5D series, from the John Deere India operator’s manual OMSJ20895, read 19 Dec 2026), 250 vs 500 hours for engine oil, hire-work tip, warranty; schedule table, 5 FAQs + FAQPage, BlogPosting, Breadcrumb; WhatsApp buttons pre-fill model + HMR (code 2912). No prices.
- Blog cards (EN + OR, static + template + Blog schema), `sitemap.xml` (+2 URLs; blog lastmod 2026-12-29), `llms.txt`, `llms-full.txt`

## 2026-12-19 – Call map: shared sign-in, "Who is calling?" list, change password
- Approved by: Venu (19 Dec 2026, "go ahead, Venu and Kajal and have an option to add additional callers")
- Backup branch before change: `backup-2026-12-19-before-calls-shared-login`
- `calls/index.html`: one shared sign-in (1sabitatraders@gmail.com). Each device is asked "Who is calling?" (Kajal, Venu) and remembers the answer; anyone signed in can add a new caller name. Calls are saved under the chosen name. New "Password" button changes the sign-in password. Still noindex, not linked, not in sitemap.

## 2026-12-18 – Staff-only customer call map at /calls/ (cloud version)
- Approved by: Venu (18 Dec 2026, "lets do a proper app on Supabase", address sabitatraders.com/calls)
- Backup branch before change: `backup-2026-12-18-before-calls-app`
- New `calls/index.html`: the customer call map, now saving to a Supabase database (project sabita-callmap, Mumbai) instead of the Google Sheet. Staff sign in with email + password; the page itself holds no customer names or numbers – they load only after sign-in, and only for emails on the team list.
- Hidden from search: `noindex,nofollow`, not in `sitemap.xml` / `llms.txt` / `llms-full.txt`, not linked from any page, so IndexNow never sends it.

## 2026-12-17 – Film page structured data fix (EN + OR)
- Approved by: Venu (17 Dec 2026, "ok")
- Backup branch before change: `backup-2026-12-17-before-film-schema-fix`
- `mati-ra-raja-john-deere-5045d-film.html` + `or/`: the "about" item for the John Deere 5045D PowerPro changed from type Product to Thing. Google Search Console reported "Product snippets: 1 invalid item" because a Product needs price/offer details; the 5045D model page keeps its full Product data. No visible change.
- `sitemap.xml` lastmod 2026-12-17 for both film pages

## 2026-12-17 – Facts page and dealer schema: add Hotfrog and Brownbook listings (EN + OR)
- Approved by: Venu (17 Dec 2026, "ok go ahead")
- Backup branch before change: `backup-2026-12-17-before-hotfrog-brownbook-links`
- Facts page "Listed on" line (EN + OR): added Hotfrog and Brownbook (both claimed by Sabita Traders on 17 Dec 2026)
- Home page dealer schema `sameAs` (EN + OR): added the Hotfrog and Brownbook profile URLs
- `llms.txt` + `llms-full.txt` "Also listed on" updated; `sitemap.xml` lastmod 2026-12-17 for home and Facts pages (EN + OR)

## 2026-12-17 – New post "2WD or 4WD John Deere in Ganjam?", subsidy re-check, PTO HP wording (EN + OR)
- Approved by: Venu (post 9 Dec; publish + subsidy re-check 17 Dec 2026 "Yes, do both"; PTO HP clarity 17 Dec)
- Backup branch before change: `backup-2026-12-17-before-2wd-post-subsidy-recheck`
- New `john-deere-2wd-or-4wd-ganjam.html` + `or/`: published 17 Dec 2026 (was planned for 15 Dec); linked from `blog.html` + `or/` and the puddling post (EN + OR)
- Subsidy re-check (facts read 16 Dec): 15 Dec tractor target release marked done (next 1 Jan, 15 Jan 2027); "Facts checked" date 16 Dec 2026 on the subsidy guide, not-eligible post and mela post (EN + OR)
- PTO HP clarity: subsidy guide FAQ asks about the "John Deere 5050D" (not "a 50 HP tractor"); answer and the table note say the band goes by PTO HP, not engine HP, and HP in brackets is engine HP (source: Odisha Pattern of Assistance, April 2025; the FM-DBT model list does not show PTO HP per model); the 2WD/4WD post says the same (EN + OR)
- `llms.txt` + `llms-full.txt` updated; `sitemap.xml` lastmod 2026-12-17 for the changed pages (EN + OR)
- Not included: mela post retitle for "Ganjam Krushi Mahotsav" (proposal c9b07cd, still awaiting approval)

## 2026-12-15 – Facts page: listings, location IDs, start date, languages (EN + OR)
- Approved by: Venu (15 Dec 2026, "Yes, Go Ahead" to changes 1–7)
- Backup branch before change: `backup-2026-12-15-before-facts-listings`
- `sabita-traders-facts.html` + `or/`: "Facts last checked" → 15 Dec 2026; new rows "Experience: family in the tractor business since 2012" and "Languages: Odia and English"; Map row adds OpenStreetMap link; new DIGIPIN row (5C4-87L-56J3); "Find us online" split into "Our official pages" (Facebook, Instagram, YouTube, LinkedIn) and "Listed on" (Google Maps, Bing Places, OpenStreetMap, IndiaMART, Justdial, TractorJunction); AboutPage dateModified 2026-12-15
- `index.html` + `or/index.html` dealer schema: sameAs adds OpenStreetMap node 14491070479, Bing Places, TractorJunction Odisha dealers; adds foundingDate 2021 and knowsLanguage or, en
- `llms.txt` + `llms-full.txt` Key facts: start 2021 / family since 2012, languages, DIGIPIN + OSM, "Also listed on"
- `sitemap.xml`: lastmod 2026-12-15 for home and Facts pages (EN + OR)
- Not yet: Mappls Pin t54dz7 (add after Mappls publishes the corrected listing)

## 2026-12-12 – New blog post: Mati Ra Raja film (EN + OR)
- Approved by: Venu (12 Dec 2026, "Publish the blog on the website in English and Odia")
- Backup branch before change: `backup-2026-12-12-before-mati-ra-raja-post`
- New post `mati-ra-raja-john-deere-5045d-film.html` + `or/` version (author M Krishna Reddy), built from the Anubhuti post frame: "In short" box, the full film, story sections, 5045D facts, test-drive box, services, 22-block grid, 7 FAQs, "About this film" note, read-next links
- Film is served from the site (`video/mati-ra-raja-odia-film-720p.mp4`, 25 MB, loads only when the visitor presses play) because it is not on YouTube yet. When it is uploaded, swap the player for the YouTube click-to-play card and add `embedUrl` to the VideoObject
- Labelled on the page as a dramatisation with AI-created visuals and fictional characters (hero, under the film, FAQ, "About this film")
- Wording matched to the live site: "400+ tractors delivered, at work in 235+ villages" (blocks page); service = Berhampur workshop + doorstep service on request (service and blocks pages); tractor facts only from the 5045D page (deere.co.in, Oct 2026). The film's own feature captions (piston cooling, rear axle) are not repeated on the page because they are not on our 5045D page
- Structured data: BlogPosting, VideoObject (contentUrl = the MP4, 4 min 19 s, language Odia), FAQPage, BreadcrumbList; `video_play` event sent to GA4 on first play
- Also: new first card on `blog.html` and `or/blog.html` (+ Blog structured data), `sitemap.xml` (72 URLs; blog pages lastmod 12 Dec), `llms.txt`, `llms-full.txt`; new images `images/mati-ra-raja-odia-film-john-deere-5045d*.webp` and `images/og/…jpg` (the film's thumbnail)
- Odia text is a draft in the site's usual mixed Odia-English style; needs a native-speaker read
- To undo: revert this commit (the video file stays in git history)

## 2026-12-11 – New blog post: John Deere Anubhuti app guide (EN + OR)
- Approved by: Venu (11 Dec 2026, "Write and post a blog on our website about Anubhuti App, and the Guide, in both Odia and English")
- Backup branch before change: `backup-2026-12-11-before-anubhuti-blog`
- New post `john-deere-anubhuti-app-guide.html` + `or/` version (author M Krishna Reddy): quick answer, Odia video card, install / add tractor / book service / parts / features steps, free install help CTA, all 22 Ganjam blocks, 7 FAQs, sources (Play Store, App Store, JD India FAQ). Schema: BlogPosting (about: MobileApplication Anubhuti), FAQPage, BreadcrumbList; VideoObject added once the YouTube video is live.
- Same day: YouTube video published (https://youtu.be/Et_yfxlCrmE); video card now links to it and VideoObject added (EN + OR).
- Blog (EN + OR): new card first and in Blog schema. Farmer resources (EN + OR): new "Anubhuti app" section above Celebrations, plus jump button. Sitemap, llms.txt, llms-full.txt updated. New images: images/john-deere-anubhuti-app-odia-video(-480/-960).webp, images/og/john-deere-anubhuti-app-odia-video.jpg.

## 2026-12-10
- Added Microsoft Clarity (project zqkavks6b9) to 70 pages: loads after page load, skipped for staff (?staff=1). Privacy page EN + Odia note added. Backup: backup-2026-12-10-before-clarity.

## 2026-12-09 – Homepage film loads YouTube only on tap (EN + OR)
- Approved by: Venu (9 Dec 2026)
- Backup branch before change: `backup-2026-12-09-before-home-video-facade`
- Homepage (EN + OR): the film embed is now a thumbnail with a play button (same click-to-play as the model pages); the YouTube player loads only when a visitor taps it. No text change; VideoObject unchanged. Reason: PSI 9 Dec, Odia home 79 (TBT 870 ms) from ~950 KB YouTube player JS.

## 2026-12-08 – shorter titles/descriptions, decision-guide links, ChatGPT feed
- Titles shortened to fit Google results (EN + OR): 5039D, 5042D, 5045D, 5310, 5405, 5075E model pages ("Price in Odisha | Berhampur", "Specs" dropped), EMI calculator, Farm Mechanisation Mela. Same text in og/twitter tags and llms files.
- Meta descriptions trimmed to ≤165 characters on 13 pages (EMI, exchange, subsidy guide, blocks (OR), puddling, Mela, on-road price, 5036D vs 5045D, facts) – same facts, fewer words.
- Model pages now link to the decision guides: 5036D → 5036D vs 5045D; 5039D, 5042D, 5050D, 5105 → 40–50 HP guide; 5045D → both (EN + OR).
- New: images/feed/*.jpg (JPEG copies of tractor photos) and feeds/chatgpt-products.jsonl.gz (ChatGPT Business Hub product feed, 15 variants, prices as on model pages).
- Backup branch: backup-2026-12-08-before-titles-links.
- Also 2026-12-07: favicon (ST on John Deere green) and automatic IndexNow on every push (.github/workflows/indexnow.yml).

## 2026-12-06 (film v11)
- Homepage (EN + OR): Mati Sabu Mane Rakhe embed, link and VideoObject now point to the corrected YouTube upload UoMwnELqZU8 (narration says 400+). Old video bE3UPe36Cww retired.

## 2026-12-06 – 400+ consistent on the blocks page
- Blocks page (EN + Odia): headline stat 340+ → 400+ tractors delivered; villages 235 → 235+; meta/og/JSON-LD descriptions updated; source note now says 400+ is deliveries to date, village and block counts are John Deere records as of Oct 2023. llms.txt and llms-full.txt updated. Backup: backup-2026-12-06-before-400-blocks.

## 2026-12-05 – Author M Krishna Reddy linked to his LinkedIn profile (EN + Odia)
- Approved by: Venu (5 Dec 2026)
- Backup branch before change: `backup-2026-12-05-before-author-linkedin`
- All blog posts (EN + Odia): author name in "About the author" now links to https://www.linkedin.com/in/mkrishnareddy-sabitatraders; BlogPosting author Person gets "url" + "sameAs" (also Blog schema on blog.html). sitemap lastmod updated.

## 2026-12-04 – New post: Farm mechanisation melas in Ganjam 2026-27 (EN + Odia) + news item + internal links
- Approved by: Venu (4 Dec 2026: "Prepare and post ... write a blogpost as well ... do the back linking")
- Backup branch before change: `backup-2026-12-04-before-mela-post`
- New: farm-mechanisation-mela-ganjam-2026.html and or/farm-mechanisation-mela-ganjam-2026.html (from the official SOP, letter 30 Nov 2026, FM-DBT portal 2 Dec 2026, Annexure-1 schedule: Chhatrapur and Bhanjanagar Nov–Dec 2026; Berhampur district mela Dec 2026 – Jan 2027). BlogPosting + FAQPage + Breadcrumb schema; mela WhatsApp prefills.
- Resources (EN + OR): news item "2 Dec 2026 – Farm mechanisation melas: three in Ganjam", "Ganjam mela 2026-27" button, sources "latest 2 Dec 2026".
- Internal links to the post: blog (card + Blog schema), subsidy guide (Quick answer line + Read next), not-eligible post and on-road post (Read next), EN + OR.
- sitemap.xml (+2 URLs, 8 lastmods), llms.txt, llms-full.txt.
## 2026-12-04 – Homepage: "Watch our film" section (EN + Odia)
- Approved by: Venu (4 Dec 2026: "lets do that", "and have it indexed")
- Backup branch before change: `backup-2026-12-04-before-film-embed`
- Homepage (EN + Odia): new film section under "What do you need?" with the YouTube embed (youtube-nocookie, lazy-loaded), WhatsApp and call buttons, link to YouTube; VideoObject added to the page JSON-LD. sitemap lastmod for both homepages set to 2026-12-04.

## 2026-12-04 – On-road guide: one sample worked example (5045D 2WD)
- Approved by: Venu (4 Dec 2026: "a worked out sample example is fine", not one per model)
- Backup branch before change: `backup-2026-12-04-before-onroad-sample`
- On-road price post (EN + Odia), Quick answer: single sample 5045D 2WD MRP ₹8.60 lakh → about ₹9.12 lakh on-road; other models' breakdown on WhatsApp only.

## 2026-12-04 – On-road guide: typical RTO/insurance amounts removed
- Approved by: Venu (4 Dec 2026: content should make farmers call, WhatsApp or visit; no figures that let them or competitors work out on-road prices)
- On-road price post (EN + Odia): "Typical amounts" line removed; exact breakdown stays on WhatsApp.

## 2026-12-04 – On-road guide: RTO amount as ₹41,000
- Approved by: Venu (4 Dec 2026: RTO and road tax including fitness cost about ₹41,000)
- On-road price post (EN + Odia): "about 5% of listed price" replaced with "RTO registration, including road tax and fitness, comes to about ₹41,000".

## 2026-12-04 – On-road price guide: typical registration and insurance amounts
- Approved by: Venu (4 Dec 2026: RTO is 2.5% + 2.5% of the listed price; insurance about ₹11,500)
- Backup branch before change: `backup-2026-12-04-before-onroad-amounts`
- On-road price post (EN + Odia), Quick answer: new line "registration (road tax and fees) comes to about 5% of the tractor's listed price, and first-year insurance to about ₹11,500"; exact figures still on WhatsApp.

## 2026-12-04 – EMI page targets "John Deere EMI calculator"; links to the 5045D vs 5050D post
- Approved by: Venu (4 Dec 2026, standing OK for obvious improvements)
- Backup branch before change: `backup-2026-12-04-before-emi-title-links`
- EMI page (EN + Odia): title, og/JSON-LD name, meta description and H1 now lead with "John Deere tractor EMI calculator" (GSC queries "john deere emi calculator", "john deere finance emi calculator"; page not in Google top 10).
- 5045D and 5050D model pages (EN + Odia): added a link to the "5045D or 5050D" post next to the puddling-guide link (the post had only one internal link, from the blog).
- llms.txt / llms-full.txt updated.

## 2026-12-03 – Delivered count 340+ → 400+
- Approved by: Venu (3 Dec 2026)
- Backup branch before change: `backup-2026-12-03-before-400plus`
- "340+ John Deere tractors delivered / at work" changed to "400+" on 14 pages (EN + Odia: home stats and badge, About, facts page, 4 blog posts) plus llms.txt and llms-full.txt. Basis: 346 tractors in the John Deere population file (to Sep 2023) + 63 later deliveries in the Sabita register = 409.
- Not changed: Ganjam blocks page (EN + Odia) and its llms entry keep "340+ tractors in 235 villages", because all its block, village and survival figures come from the Oct 2023 John Deere file.

## 2026-12-02 – News: lapsed permit re-apply after 60 days (Resources page + subsidy-not-approved post)
- Approved by: Venu (2 Dec 2026)
- Backup branch before change: `backup-2026-12-02-before-news-60-day-rule`
- Resources page (EN + Odia), "Latest from the Agriculture Department": new 25 Nov 2026 item "Lapsed permit? Re-apply after 60 days, not 3 months" (Modified Operational Modality 2026, cl. 5.11; booking 10 days, permit 30/45 days). Sources line now "latest 25 Nov 2026" and names the modified rules.
- Subsidy-not-approved post (EN + Odia): "Updated 25 Nov 2026" notice above the Quick answer; dateModified 2 Dec 2026.

## 2026-12-02 – Post "5045D or 5050D" rewritten: choose by your work (own fields plus hire work)
- Approved by: Venu (2 Dec 2026)
- Backup branch before change: `backup-2026-12-02-before-5050d-post-rewrite`
- Post john-deere-5045d-vs-5050d-paddy-ganjam.html (EN + Odia): "8–15 acres" framing removed (most Ganjam farmers are marginal). New title "John Deere 5045D or 5050D in Ganjam: Own Fields Plus Hire Work"; advice by work (own fields plus hire nearby → 5045D PowerPro 4WD; hire across many villages or road haulage → 5050D); "small land is no barrier to the subsidy" (Modified Operational Modality 2026, cl. 2.1); WhatsApp CTAs "Get model + EMI for my work" with village/work prefill; 5 FAQs; 6 min read. Blog cards (EN + Odia), llms.txt and llms-full.txt updated.

## 2026-12-02 – Lapsed subsidy permit: re-apply after 60 days; new post "5045D or 5050D"
- Approved by: Venu (2 Dec 2026)
- Backup branch before change: `backup-2026-12-02-before-60day-rule-5050d-post`
- Subsidy facts (14 pages EN + Odia, llms.txt, llms-full.txt): per the FM-DBT "Modified Operational Modality 2026" (letter 32566, 25 Nov 2026, clause 5.11), a farmer whose booking or permit lapses can apply again 60 days after the last permit expired (was "3 months"). 1 Dec 2026 tractor top-up now shown as done; next releases 15 Dec 2026, 1 Jan and 15 Jan 2027 (3 PM). Source links point to fmdbt.agriodisha.nic.in/assets/pdf/32566.pdf ("Modified Operational Modality 2026 (PDF)"). "Facts checked against these on" updated to 2 Dec 2026 on the subsidy guide and the not-eligible post.
- New blog post (EN + Odia): "John Deere 5045D or 5050D for 8–15 acres of paddy in Ganjam?" (john-deere-5045d-vs-5050d-paddy-ganjam.html). Specs from deere.co.in checked 2 Dec 2026; approved price ranges only; FAQPage schema. Added to blog.html (EN + Odia), sitemap.xml, llms.txt and llms-full.txt.

## 2026-12-01 – Exchange: no online values; showroom inspection by our exchange partner
- Approved by: Venu (1 Dec 2026)
- Backup branch before change: `backup-2026-12-01-before-exchange-page`
- Exchange page (EN + Odia): indicative ₹ value calculator and "price you paid" box removed. New title "Exchange Your Old Tractor for a New John Deere"; panel "Value fixed only after inspection" (no exchange prices online; send details on WhatsApp, visit the Berhampur showroom with the tractor; ask which brands we take). Steps: send details → visit with tractor → inspection and valuation by our exchange partner → value goes towards the new John Deere. WhatsApp message no longer carries price paid or a website estimate.
- Site-wide (64 pages + llms.txt, llms-full.txt): footer now "Prices and EMI on this site are indicative"; "Check exchange value", "indicative value in one minute", "any brand" and "free inspection at your village" replaced with the showroom-inspection wording (home, EMI page and FAQ schema, About, farmer resources, blog links).

## 2026-12-01 – Subsidy slabs by PTO HP; subsidy-guide title; enquiry forms need name + mobile only
- Approved by: Venu (1 Dec 2026)
- Backup branch before change: `backup-2026-12-01-before-pto-subsidy-forms`
- Subsidy wording on 28 pages (EN + Odia) plus llms.txt and llms-full.txt: "₹1.2 lakh up to 48 HP / ₹1.5 lakh from 50 HP" replaced with the official slabs from the Odisha Pattern of Assistance w.e.f. April 2025 (ofmrdc.odisha.gov.in/permanentFiles/13562.pdf): ₹1,20,000 for above 20 up to 40 PTO HP, ₹1,50,000 for above 40 up to 70 PTO HP. Subsidy-guide and second-purchase tables now show PTO HP bands. Model amounts unchanged (5105, 5039D, 5045D at ₹1.2 lakh and 5050D at ₹1.5 lakh confirmed by Ganjam FarmDBT permits 2023-26).
- Subsidy guide (EN + Odia): new title "Odisha Tractor Subsidy 2026: Amount, Eligibility & How to Apply" and new meta/OG description (up to ₹1.5 lakh, eligibility, FM-DBT steps, what to do if rejected).
- Enquiry forms on 24 pages (EN + Odia): only name and mobile required; village marked optional; disabled button reads "Enter name and mobile to send". WhatsApp message drops "from …" when no village is given. Service-booking form unchanged.
- Ganjam blocks page: WhatsApp message said "near Aska" for every block; now "in Ganjam".

## 2026-11-26 – Odia font after page load; new post "5036D or 5045D"; puddling-guide link fix
- Approved by: Venu (26 Nov 2026)
- Backup branch before change: `backup-2026-11-26-before-odia-font-5036d-post`
- All 32 Odia pages: the Odia web font (noto-sans-oriya.woff2, 73 KB) now loads after the page's load event instead of with the page, so the main photo and text are not held back by it. Text shows in the phone's own Odia font for a moment, then switches. Local Lighthouse (mobile, median of 3) on the Odia home: first paint 1.65 → 1.06 s, LCP 2.40 → 1.96 s. Screenshots identical once the font has loaded.
- New blog post (EN + Odia): "John Deere 5036D or 5045D for a small farm in Ganjam?" (john-deere-5036d-vs-5045d-small-farm-ganjam.html). Specs from deere.co.in checked 25 Nov 2026; approved price ranges only; FAQPage schema. Added to blog.html (EN + Odia), sitemap.xml, llms.txt and llms-full.txt.
- 40–50 HP guide (EN + Odia): "paddy puddling guide" and the "Best tractor for paddy puddling" read-next link now go to the puddling post (they pointed back to the same page).

## 2026-11-24 – Shorter titles and leaflet alt text (Bing Site Scan)
- Approved by: Venu (24 Nov 2026)
- Backup branch before change: `backup-2026-11-24-before-titles-alt`
- Titles under 70 characters: 3036EN (EN + Odia) drops "Narrow Orchard" from the title; Facts page drops ", Ganjam". og/twitter titles updated to match.
- Alt text added to the leaflet thumbnail on 5039D and 5105 pages (EN + Odia).

## 2026-11-24 – Google Analytics loads after the page
- Approved by: Venu (24 Nov 2026)
- Backup branch before change: `backup-2026-11-24-before-ga-defer`
- All 63 pages: the Google Analytics (gtag.js) script now loads after the page's load event instead of during load, so it no longer competes with the main photo on slow connections. Event queueing (dataLayer) unchanged; very quick bounces (<1–2 s) may go unrecorded.
- Home (EN + Odia): second slideshow photo set to low fetch priority (still loads early).

## 2026-11-24 – Smaller tractor card photos for phones
- Approved by: Venu (24 Nov 2026)
- Backup branch before change: `backup-2026-11-24-before-card-thumbs`
- 240 px and 360 px versions of all 13 tractor photos added to srcset on 10 pages (home, comparison and model pages, EN + Odia). Phones now download ~3–9 KB per card photo instead of 8–20 KB (home cards ~150 KB → ~66 KB). No visual change.

## 2026-11-24 – Mobile readability and speed
- Approved by: Venu (24 Nov 2026)
- Backup branch before change: `backup-2026-11-24-before-mobile-speed`
- All pages (EN + Odia): text links at least 24 px tall; on phones, body text 14–15 px raised to 16 px (Odia 17 px); model-page menu fades at the edge to show it scrolls.
- All enquiry forms: autocomplete for name, mobile and village (68 fields).
- Home (EN + Odia): second slideshow photo no longer lazy/low priority (it was the measured LCP image, 3.9 s on mobile); 720 px versions of both slideshow photos added to srcset.
- Re-compressed six large photos (workshop, 5405, 5105 4WD, 5310, 5042D) with no visible loss; leaflets/brochure untouched.

## 2026-11-24 – Odia button font + contact map fallback
- Approved by: Venu (24 Nov 2026)
- Backup branch before change: `backup-2026-11-24-before-odia-font-map`
- All English pages: the "ଓଡ଼ିଆ" language button now uses the Noto Sans Oriya label font already loaded (was defined but never applied), so it no longer shows empty boxes on devices/crawlers without an Odia font.
- Contact page (EN + Odia): address and an "Open in Google Maps" link sit behind the map, so the box is never blank when the map cannot load; the live map covers it as before.

## 2026-11-24 – Clearer phone-number wording (Facts page + llms.txt)
- Approved by: Venu (24 Nov 2026)
- Backup branch before change: `backup-2026-11-24-before-phone-wording`
- Facts page (EN + Odia): "not ours" line replaced with positive wording: call/WhatsApp 89085 89085 (main) or 93375 00337; only numbers used for sales, service and enquiries; if another website shows a different number, use 89085 89085. No other numbers named.
- llms.txt and llms-full.txt: added the same statement under the phone line.

## 2026-11-24 – Justdial listing linked as an official page
- Approved by: Venu (24 Nov 2026)
- Backup branch before change: `backup-2026-11-24-before-justdial-link`
- Facts page (EN + Odia): Justdial added to "Our official pages" (listing 9999PX680…H2V9, renamed from Krishna Motors; Justdial ticket LCS-6WJYILN8).
- Home page (EN + Odia): Justdial listing added to Organization `sameAs`.

## 2026-11-24 – IndiaMART catalogue linked as an official page
- Approved by: Venu (24 Nov 2026)
- Backup branch before change: `backup-2026-11-24-before-indiamart-link`
- Facts page (EN + Odia): IndiaMART added to "Our official pages" (https://www.indiamart.com/sabitatraders-berhampur/).
- Home page (EN + Odia): IndiaMART catalogue added to Organization `sameAs` in structured data.

## 2026-11-24 – Finance page answers (S2) and "How did you hear about us?" (M2)
- Approved by: Venu (24 Nov 2026)
- Backup branch before change: `backup-2026-11-24-before-s2`
- Finance & EMI page (EN + Odia): Quick answer box (lenders, CIBIL above 700, example EMI, documents, loan + subsidy), Example EMIs table (₹6 / ₹8 lakh, 5 years, 9/12/14% example rates, not offers), 3 new FAQs at the top (EMI on ₹8 lakh, fastest bank, low CIBIL) plus FAQ schema.
- Enquiry forms on 22 pages (EN + Odia): optional "How did you hear about us?" drop-down. Choice is added to the WhatsApp message as "Heard via: …" and sent to Google Analytics as `heard` on `enquiry_submit` (no personal data).

## 2026-11-24 – Official sources line on subsidy posts (S4)
- Approved by: Venu (24 Nov 2026)
- Backup branch before change: `backup-2026-11-24-before-s4`
- Subsidy guide and "Not eligible" post (EN + Odia): "Official sources" line under the Quick answer box (FM-DBT portal, Go-Sugam, Krushak Odisha, Operational Modality 2026 PDF) with the date facts were checked (21 Nov / 20 Nov 2026). Portal and PDF re-validated live on 24 Nov.

## 2026-11-24 – Name Sabita in 2WD/4WD and 5045D vs 5050D answers (S3)
- Approved by: Venu (24 Nov 2026)
- Backup branch before change: `backup-2026-11-24-before-s3`
- 5045D PowerPro (EN + Odia): new FAQ "Should I buy the 5045D 2WD or 4WD for paddy?" (2nd), naming Sabita Traders; FAQ schema updated.
- Compare page (EN + Odia): opening line names Sabita Traders; new FAQ "5045D or 5050D: which is better for wet paddy land?" (2nd); FAQ schema updated.
- Sitemap lastmod updated for the 4 pages.

## 2026-11-24 – "Facts about us" page (EN + Odia)
- Approved by: Venu (24 Nov 2026)
- Backup branch before change: `backup-2026-11-24-before-facts`
- New pages: /sabita-traders-facts.html and /or/sabita-traders-facts.html — dated key facts (address, hours, phones, models, subsidy, 11 finance partners, started 2021 as Sabita Traders), key-facts box first, AboutPage + Breadcrumb schema.
- Footer on 60 pages: "Facts about us" link next to Privacy.
- llms.txt: facts page listed first under Key facts. Sitemap: both pages added.

## 2026-11-21 – Self-hosted fonts (no Google Fonts)
- Approved by: Venu (21 Nov 2026)
- Backup branch before change: `backup-2026-11-21-before-fonts`
- New /fonts: Oswald (500–700), Noto Sans (400–700), Noto Sans Oriya (400–700, full for Odia pages; 3 KB label subset for the "ଓଡ଼ିଆ" button on English pages), subset to characters used on the site; OFL licence files included.
- 59 pages + review page + 404: Google Fonts preconnect/preload/noscript links replaced by inline @font-face (font-display: swap).

## 2026-11-21 – Phone speed: no second redraw on load, lighter images
- Approved by: Venu (21 Nov 2026), after before/after test results
- Backup branch before change: `backup-2026-11-21-before-speed` (at 70c36f5)
- Runtime (52 template pages): on first mount, keep the pre-rendered page if it matches the render (only attach handlers); otherwise redraw as before.
- Home (EN + OR): model card images use `sizes="(max-width:760px) 130px, 33vw"`; new 480w versions for 5045D, 5050D, 5405 cards.
- Hero images (paddy field, puddling special; 480/960/full) re-encoded at WebP q68 (~25% smaller).
- Model pages (10 EN + 10 OR): main photo `fetchpriority="high"`.
- Local Lighthouse mobile: home 74 → 91 (LCP 3.3 s → 2.8 s); 5045D 94 → 96.
## 2026-11-21 – Review helper: Odia and English only
- Approved by: Venu (21 Nov 2026) – match the website's languages
- Backup branch before change: `backup-2026-11-21-before-remove-te-hi`
- `review/index.html`: Telugu and Hindi removed (buttons, text, review sentences, fonts). Odia stays the default, English one tap away.

## 2026-11-21 – Review helper: keyboard-mic tip removed
- Approved by: Venu (21 Nov 2026) – keyboard voice typing was not working well; removed to avoid frustration
- Backup branch before change: `backup-2026-11-21-before-remove-mic-tip`
- `review/index.html`: step 4 is now only the optional text box (typing). No voice features remain.

## 2026-11-21 – Review helper: Speak button removed, keyboard-mic tip instead
- Approved by: Venu (21 Nov 2026)
- Backup branch before change: `backup-2026-11-21-before-remove-speak`
- `review/index.html`: removed the in-page Speak button (browser speech recognition, mic permission pop-up) to cut a failure point. Step 4 now has the text box plus a one-line tip in all 4 languages to use the phone keyboard's microphone.
- Analytics: `review_speak_start` event removed; `review_copy_post` now sends `own_words` (yes/no) instead of `spoke`. Review text is still never sent.

## 2026-11-21 – New customer review helper at /review (not linked from menus)
- Approved by: Venu (21 Nov 2026), after preview of the Claude test version; analytics approved
- Backup branch before change: `backup-2026-11-21-before-review-tool`
- New `review/index.html` → www.sabitatraders.com/review: customer taps Good/OK/Not good, optional details and own words (Speak button uses the phone's speech recognition), review is built only from their answers, one button copies it and opens the Google review page. Odia (default), English, Telugu, Hindi. Help line 89085 89085 shown on any "Not good". No AI, no stored data, no rewards.
- Not in menus or sitemap; page has `noindex, nofollow`.
- Analytics (G-B5JR51T46D, same staff flag as the site): events review_overall (rating), review_speak_start, review_copy_post (copied, edited, number of details, spoke yes/no), language_switch. The review text, names and phone numbers are never sent.
- Desktop: questions on the left, live review on the right; phone: single column.
- Odia, Telugu and Hindi wording is a draft pending native-speaker review.

## 2026-11-21 – On-road price post: tractor image no longer cropped on desktop
- Approved by: Venu (21 Nov 2026), after preview
- Backup branch before change: `backup-2026-11-21-before-onroad-img`
- `tractor-on-road-price-odisha.html` + `or/`: 5045D cutout image `object-fit:cover` → `contain`.

## 2026-11-21 – Analytics tracking upgrade, new titles, 404 page
- Approved by: Venu (21 Nov 2026), after preview of titles and 404 page
- Backup branch before change: `backup-2026-11-21-before-analytics`
- Tracking script (all pages): WhatsApp tag now `[Website: <page> · Ref XXXX]`; events carry page, page_type, lang, placement, wa_ref; new events enquiry_submit, directions_click, review_click, next_step_click, emi_calculate, exchange_check, language_switch, social_click; video_click only for real video links. No name/phone/village sent to GA.
- Tracking added to About, Privacy, Compare (EN + OR), which had none.
- Unique data-page names for blog posts, subsidy guide, and Odia Blog/Careers/Areas.
- Staff flag: open any page once with `?staff=1` (undo with `?staff=0`) → visits sent with traffic_type=internal.
- Internal home links: `index.html` → `./`.
- New `404.html` (noindex).
- Titles: home "John Deere Tractor Showroom in Berhampur, Ganjam"; 10 model pages "… Price in Odisha, Specs | Berhampur" (EN + OR equivalents).

## 2026-11-21 – Two new blog posts: paddy puddling guide and on-road price explained (SEO/AEO/GEO/CRO)
- Approved by: Venu (21 Nov 2026), drafts approved in chat, publish approved after preview
- Backup branch before change: `backup-2026-11-21-before-puddling-onroad-posts`
- New: `best-tractor-for-paddy-puddling-ganjam.html` + `or/` (2WD vs 4WD, HP, Paddy Special Rotary Tiller vs Puddler cum Leveler, 4WD price table with MRP/after subsidy, buying season, see one working nearby; 5 FAQs; sources: Ganjam district agriculture dept (paddy 2,23,500 ha; irrigation 61% kharif / 12% rabi), Operational Modality 2026, our sales records)
- New: `tractor-on-road-price-odisha.html` + `or/` (MRP = tractor only; RTO registration OD07/OD32 with papers; insurance; DBT subsidy paid to the farmer's bank after verification; loan and hypothecation; how we help; 5 FAQs; sources: Operational Modality 2026, Motor Vehicles Act 1988 s.39/s.146, our subsidy guide)
- Both: answer-first summary, quick answer box, WhatsApp buttons and page-specific sticky WhatsApp message (Odia pages send Odia text), enquiry form, BlogPosting + FAQPage + BreadcrumbList schema, EN/OR hreflang
- Wiring: blog index cards and Blog schema (EN + OR); "What's in the on-road price ›" link in the price box on all 10 model pages (EN + OR); puddling guide link on 5045D, 5105, 5050D pages and the implements page; on-road link in the subsidy guide; sitemap (+4 URLs); llms.txt entries; llms-full.txt regenerated
- Checks: links 0 broken; clicks replayed with no script errors; form and sticky WhatsApp messages tested (EN + OR); Lighthouse new pages 99–100 performance, 98 accessibility, 100 SEO

## 2026-11-21 – Competitor and AI-search audit: fixes on the site
- Approved by: Venu (21 Nov 2026). Directory correction emails parked; comparison stays John Deere only; neutral price FAQ approved; no Telugu page for now
- Backup branch before change: `backup-2026-11-21-before-ai-search-fixes`
- Home (EN + OR): loan-and-subsidy FAQ corrected (register on Go-Sugam, then book on the FM-DBT portal) in text and schema; new FAQ "Is Sabita Traders the John Deere dealer in Berhampore, West Bengal?" (answer: no, Brahmapur, Ganjam, Odisha)
- 10 model pages (EN + OR): new FAQ "Why do some websites show a different price for this tractor?" (neutral, no competitor named), text and schema
- Subsidy guide (EN + OR): FM-DBT portal linked; new "Sources" list (FM-DBT portal, Go-Sugam, Operational Modality 2026 and 2024, Krushak Odisha); visible "Updated 21 Nov 2026"
- Schema on all pages: one consistent dealer node (same description; areaServed = Berhampur, Aska, Bhanjanagar, Ganjam district + all 22 blocks); contact languages English and Odia; John Deere logo removed from the careers JobPosting
- Dates: dateModified 2026-11-21 on pages whose content changed today; sitemap lastmod now taken from each page's dateModified or its last git change (was the same date on 52 URLs)
- llms-full.txt regenerated from the current English pages (27 pages; adds about, blocks, not-eligible; current prices and FAQs)
- Checks: all JSON-LD parses; no new markup errors; every click replayed, only the new FAQs/sources differ; no script errors

## 2026-11-21 – Design audit, Wave 2 (next steps, links, Odia readability, consistency)
- Approved by: Venu (21 Nov 2026)
- Backup branch before change: `backup-2026-11-21-before-design-wave2`
- "Next steps" strip above the footer (EN + OR): 10 model pages (compare, exchange value, subsidy, WhatsApp price), exchange (tractor prices, EMI, subsidy, WhatsApp), EMI (tractor prices, compare, subsidy, WhatsApp), service (book on WhatsApp, exchange, tractors, implements)
- Footer on all pages: added "Compare models" and "Subsidy guide"; home tractor section: "Compare models by HP and use" link
- Odia pages: 10/12/13/14px text bumped to 12/13.5/14.5/15px; line height 1.55 for table cells, labels, buttons and spans; underline offset for Odia script
- Exchange tool (EN + OR): WhatsApp message includes year/condition/tyres/papers only if the farmer chose them (or entered a price, so the estimate's inputs are sent)
- Desktop: menu kept on one row (smaller gaps 1101–1239px; padding fix when it wraps at ≤1100px); round floating WhatsApp button only on screens ≥1340px, placed in the empty side margin so it never covers content
- Buttons: all rounded; yellow reserved for WhatsApp ("Get directions", "Check exchange value" -> green; "Rate us on Google" -> outline)
- Accessibility: visible focus outline (dark ring + yellow halo); form field borders darker (#8C8A80)
- Checks: every click replayed on all pages, only new links differ; no script errors; no new markup errors; 0 broken links; CLS 0; Lighthouse unchanged (model 98, contact 99)

## 2026-11-21 – One delivery figure (340+) and real showroom photo on home
- Approved by: Venu (21 Nov 2026): "keep it 340+ as consistent"; showroom photo is real; all 11 lender tie-ups confirmed active (logos unchanged)
- Backup branch before change: `backup-2026-11-21-before-340-showroom-photo`
- Ganjam blocks page (EN + OR): headline stat, meta description and schema 346 -> 340+; llms.txt and llms-full.txt likewise. Source note (John Deere records, Oct 2023) unchanged
- Home (EN + OR): real Sabita Traders showroom/workshop photo added to "Visit our Berhampur showroom" (lazy, sized, srcset, no layout shift)
- Checks: clicks replayed on the 4 changed pages, only difference 346 -> 340+; no script errors

## 2026-11-21 – Design audit, Wave 1 (enquiries and phone usability)
- Approved by: Venu (21 Nov 2026)
- Backup branch before change: `backup-2026-11-21-before-design-wave1`
- Source: 8-reviewer design audit (mobile, conversion, layout, Odia typography, brand, accessibility, consistency, navigation); findings checked against the pages before fixing
- Model pages (10 EN + 10 OR): phone-only price strip under the title (MRP, after-subsidy, "Get today's on-road price on WhatsApp"); phone photo 420 -> 220px and title 48 -> 34px so it fits the first screen
- Sticky WhatsApp button now sends the page's own message: model pages (on-road price for the chosen drive), service, subsidy guide, not-eligible post, EMI, exchange, Aska, Bhanjanagar (EN + OR; Odia translation at tap verified)
- Home (EN + OR): "What do you need?" tiles under the hero (Buy / Loan & subsidy / Exchange / Service); compact tractor cards on phones; "Get on-road price" text link -> yellow "On-road price on WhatsApp" button; stats 2 per row on phones; "5 yrs" stat -> "5-year John Deere warranty (or 5,000 hours)"; hero text overlay even on phones
- Phone menu (all pages): order Home, Tractors, Finance, Service, Contact, Exchange, Implements, Resources, Blog, Areas; current page scrolled into view
- Odia contact form: dropdown had no selected option and sent English; options now carry the English values (translated at tap)
- Subsidy guide (EN + OR): 3-column subsidy table becomes stacked cards on phones
- Farmer resources (EN + OR): removed "delivery moments will be added here" line; YouTube thumbnails maxresdefault -> hqdefault (lighter, always exists)
- WhatsApp and phone icons on all WhatsApp/Call buttons (CSS, site-wide)
- Checks: every click/select replayed on all pages, only intended differences; 0 broken links; no new markup errors; CLS 0; home realistic phone test 97-98, main photo 2.3-2.4 s

## 2026-11-21 – Technical audit, part 2: lighter Odia pages, faster Odia homepage
- Approved by: Venu (21 Nov 2026)
- Backup branch before change: `backup-2026-11-21-before-odia-slim`
- All template pages (48): template indentation removed; Odia pages keep only the translation entries they use (verified: 524 clicks/selects replayed, identical to the live site; no translation lost). Odia pages ~25% smaller (gzipped), e.g. or/index 39.5 KB -> 30.0 KB
- Homepage (EN + Odia): main photo sized for phones (`sizes="100vw"`), second hero photo marked low priority
- Odia homepage: main-photo preload now uses the phone-sized versions (it was downloading the photo twice); model cards now get phone-sized images (they had an empty srcset and loaded full-size)
- Results (Lighthouse mobile, all 60 pages): performance avg 96.3 -> 98.2 (lowest 86 -> 92); accessibility 97.7 -> 98.1; SEO 100. Odia homepage realistic phone test 91 -> 96, main photo 3.4 s -> 2.8 s
- Look and feel unchanged; no broken links, no script errors

## 2026-11-20 – New blog post: "Not eligible for the tractor subsidy?" (SEO/AEO/GEO/CRO)
- Approved by: Venu (20 Nov 2026)
- Backup branch before change: `backup-2026-11-20-before-not-eligible-post`
- New: `tractor-subsidy-not-eligible-odisha.html`, `or/tractor-subsidy-not-eligible-odisha.html` (built from the subsidy-guide page frame; author M Krishna Reddy, MD)
- Content: answer-first summary, "find your reason" table (Farmer ID, target full, permit lapsed, 5-year moratorium, implement refused, loan rejected), one section per reason, loan/exchange/KCC routes, group and rental routes, mistakes list, 7 FAQs, author box, linked official sources
- Facts checked against: Odisha FM-DBT Operational Modality 2026 (cl. 2.1 repeat subsidy 100/75/50%, 4.1 WSHG up to 33% target at 75%, 5.10 implements only for tractor owners, 5.11 lapsed permit 3-month wait); RBI collateral-free agri loans ₹2 lakh (6 Dec 2024); RBI MISS/KCC 2025-26 (7%, 3% prompt repayment, ₹3 lakh); Balaram notification (groups of 5+); AIF CHC minimum 4 machines (Canara Bank). Second-subsidy rupee figures (₹90,000 / ₹1,12,500) are our calculation from the 75% rule and are labelled as such
- CRO: WhatsApp button in the hero, a pre-filled WhatsApp "Ask us" on every reason row (message names the reason), two in-article help boxes (next target release; loan options), sticky side panel, enquiry form reworded; reasons table becomes stacked cards on mobile so the button stays visible
- Structured data: BlogPosting (citations, isBasedOn the subsidy guide), BreadcrumbList, FAQPage (7 Q&A)
- Site-wide: new card first on the Blog page (EN + Odia) and in the Blog's blogPost list; subsidy guide links to the new post (loan section + Read next, EN; Read next, Odia); sitemap.xml (+2 URLs) and llms.txt updated
- To undo: revert this commit

## 2026-11-21 – Technical audit fixes (speed, search markup, links, accessibility)
- Approved by: Venu (21 Nov 2026) – "fix all"; stock status (availability) held back pending his decision; Odia page-weight work (#4) to follow as its own step
- Backup branch before change: `backup-2026-11-21-before-tech-fixes`
- Fonts load without blocking the page on all pages; English pages no longer download the full Odia font (only the few Odia letters they show)
- Phone-sized copies of 20 large photos (480 px and 960 px) with srcset; homepage hero photo fetched first (fetchpriority + matching preload)
- Measured on a simulated slow phone (Lighthouse, devtools throttling): homepage speed 88 -> 96, main photo 3.9 s -> 2.8 s; Odia homepage 87 -> 92, 4.0 s -> 3.3 s
- Structured data: dealer map coordinates and price range on every page; 2WD/4WD product variants now carry an image; blog listing posts carry an image
- Links: 8 John Deere implement links (moved by John Deere) now point to John Deere's implements page, labelled "John Deere implement range"; Power & Technology 6.0 card points to John Deere India's YouTube channel
- Accessibility: yellow-on-green labels now white (contrast); logo link label matches its visible text
- Titles shortened on 6 pages and meta descriptions on 8 pages so Google does not cut them off

## 2026-11-21 – New About page
- Approved by: Venu (21 Nov 2026), copy and phone/desktop previews
- Backup branch before change: `backup-2026-11-21-before-about`
- New: `about.html`, `or/about.html`: farming-family story, 20+ years in agriculture and farm equipment (owner's statement), one window for subsidy (register, apply, follow up until credited), loan (11 partners), RTO registration and insurance help, exchange; service empathy section (no response-time promise yet); proof tiles (20+ years, only authorised dealer for Ganjam, 340+ tractors, 11 lenders, 22 blocks, 5-yr/5,000-hr warranty); 6 FAQs; WhatsApp CTAs
- Structured data: AboutPage + dealer record (with knowsAbout) + BreadcrumbList + FAQPage
- "About us" / "ଆମ ବିଷୟରେ" link in every footer; sitemap.xml (54 URLs); llms.txt entry; JPG link-preview image of the workshop
- Photo: existing workshop photo; swap for a team/showroom photo when available

## 2026-11-20 – Privacy notice and small cleanups
- Approved by: Venu (20 Nov 2026), including the two data-sharing lines
- Backup branch before change: `backup-2026-11-20-before-privacy`
- New: `privacy.html`, `or/privacy.html` (who we are, what the site collects: WhatsApp enquiries, Google Analytics, language choice, YouTube/Maps; how details are used and shared only on request; retention; how to correct or delete); "Privacy" / "ଗୋପନୀୟତା" link in every footer next to the GSTIN; sitemap.xml (52 URLs)
- Odia menu: "Exchange" now "ଏକ୍ସଚେଞ୍ଜ"
- Blog: "New guides every week" replaced with "Practical guides for Ganjam farmers" (EN + Odia)
- 5039D pages (EN + Odia): official John Deere India video "5039D and 5042D PowerPro" (click-to-play) + VideoObject
- Link previews: og:image now JPG copies in `images/og/` (15 images, ~1 MB) with width/height, so WhatsApp shows them reliably
- Comparison pages: analytics page label corrected (was "John Deere 5105")

## 2026-11-20 – Contact page: Managing Director line
- Approved by: Venu (20 Nov 2026). "Formerly Krishna Motors" deliberately not added (old Krishna Motors listings still show other brands; revisit once they are cleaned up)
- contact.html and or/contact.html business details: "Managing Director: M Krishna Reddy"

## 2026-11-20 – GSTIN added (lean version)
- Approved by: Venu (20 Nov 2026): GSTIN confirmed; partnership firm; MD name and former name deliberately left out
- Backup branch before change: `backup-2026-11-20-before-gstin`
- Footer on all 50 pages (EN + Odia): "GSTIN 21AEOFS3076G1ZY"
- Contact page (EN + Odia): small "Business details" block under the showroom card: Sabita Traders (partnership firm), GSTIN, link to the GST portal taxpayer search
- Structured data: legalName and taxID added to the dealer (AutoDealer) record on every page; llms.txt and llms-full.txt key facts

## 2026-11-20 – Fixes from the 100-visitor site audit (prices, Odia WhatsApp, phone layout, facts)
- Approved by: Venu (20 Nov 2026), after reviewing before/after previews
- Backup branch before change: `backup-2026-11-20-before-audit-fixes`
- Prices (homepage cards and all 20 model pages, EN + Odia): MRP shown first, after-subsidy price on its own labelled line ("After ₹1.2 lakh subsidy*: …"), 2WD and 4WD listed separately; note says the subsidy is subject to eligibility and DBT approval, with a link to the subsidy guide. Same figures as before, only the labelling changed
- Structured data: model page offers now carry the MRP as the price (were after-subsidy "lowPrice")
- Odia pages: WhatsApp messages now open in Odia (translated when the button is tapped; product names stay in English; the "[Website: …]" lead tag is kept)
- Phones: model pages show the model name, description and price box before the video and spec boxes (model name now ~540 px from the top, was ~1,330 px); the other-models buttons fit in one sliding row; the main menu fades at the right edge to show it scrolls
- Service booking form lists all 10 models
- Fixes: the "5050D" button on 12 model pages pointed to the page itself; comparison page said "the four tractors we sell" (we sell 10); top banner "Berhampur · Aska · Bhanjanagar" now reads "Showroom in Berhampur · serving all of Ganjam" (homepage and implements page); redirect page titles; llms-full.txt now lists all 10 models and the two newest pages
- Not changed (needs the dealer to confirm): implements page "5050D (45 HP model) · 5105 (35 HP model)" wording

## 2026-11-20 – Official John Deere videos near the top of 8 model pages (SEO/AEO/GEO/CRO, stopgap)
- Approved by: Venu (20 Nov 2026), as a stopgap until our own Odia walkaround videos
- Backup branch before change: `backup-2026-11-20-before-model-videos`
- Files: 3036EN, 5036D, 5042D, 5045D, 5050D, 5075E, 5310, 5405 model pages, English and `or/` (16 files)
- The small video tile in the photo strip is replaced by a large 16:9 video right under the main tractor photo, with a caption (title · John Deere India · length)
- Click-to-play: YouTube (privacy-enhanced youtube-nocookie.com) loads only when the visitor taps, so page speed is unchanged; the video keeps playing if the visitor switches 2WD/4WD; tap is tracked as `video_play`
- Structured data: VideoObject per page (title, upload date, length and thumbnail read from the official John Deere India YouTube channel on 20 Nov 2026)
- To undo: revert this commit; to replace with our own videos later, change the video ID on each page

## 2026-11-19 – New "Areas we serve" page for all 22 Ganjam blocks (SEO/AEO/GEO/CRO)
- Approved by: Venu (19 Nov 2026); owner counts, durability figures and tractor suggestions approved
- Backup branch before change: `backup-2026-11-19-before-areas-page`
- New: `john-deere-dealer-ganjam-blocks.html`, `or/john-deere-dealer-ganjam-blocks.html` (built from the Aska page frame by a generator script; one data table drives both languages)
- Content: proof stats (346 tractors, 235 villages, 88% of 10+ yr tractors in service, 4 in 5 choose 4WD), village/block search, 22 block cards by sub-division (owners, soil and crops from KVK Ganjam-I/II, suggested tractor + implement + price, WhatsApp buttons naming the block), 6 FAQs, structured data (dealer areaServed 22 blocks, BreadcrumbList, WebPage, FAQPage)
- Data sources: John Deere tractor population file (Oct 2023, totals only, no personal data); dealer sales file Jun 2022 – Oct 2026; KVK Ganjam-I report; KVK Ganjam-II block cropping systems; OrissaPOST (district agriculture office) for cotton and paddy procurement
- Known gap: Sanakhemundi has no KVK crop line (KVK Ganjam-II site blocks downloads)
- Site-wide: "Areas" / "ଅଞ୍ଚଳ" menu item before Contact on all pages; homepage "All 22 blocks of Ganjam" row; Contact page link; Aska and Bhanjanagar breadcrumbs now point to the new page; sitemap.xml (48 URLs) and llms.txt updated

## 2026-11-19 – Homepage prices and headings (SEO/AEO)
- Approved by: Venu (19 Nov 2026)
- Backup branch before change: `backup-2026-11-19-before-homepage-prices`
- Files: `index.html`, `or/index.html`, `sitemap.xml` (lastmod for / and /or/)
- Tractor cards: added each model's indicative price range (same figures as the model pages,
  llms.txt and schema); WhatsApp button "Ask price ›" renamed "Get on-road price ›"
  (Odia: "ଅନ୍-ରୋଡ୍ ଦାମ ଜାଣନ୍ତୁ ›"), same WhatsApp link and message
- Note under the grid: lower figure after Odisha subsidy (subject to eligibility), upper is MRP, tractor only
- Headings now carry search terms: John Deere tractor, tractor loans, old tractor exchange,
  John Deere service in Berhampur, Berhampur showroom, Ganjam farmers
- How the homepage is built: static HTML inside `<div id="app">` is pre-rendered from the
  template in the `DCRT.mount(...)` script + the `models` data; the Odia page uses Odia text in
  its template and the `DCRT_TR` dictionary for data values. Edit template/data, then re-render,
  so the static copy and the in-browser version stay identical.
