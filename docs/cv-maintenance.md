# CV and profile updates

`lib/profile.json` is the shared source for About copy, contact details, education, work experience, skills, certifications, and the HerbalAI capstone role. Both About and the PDF generator use its experience array and skill groups, so future corrections appear in both places. Each job has a concise website description and a list of confirmed resume duties. `lib/cv.json` holds the three-line professional summary and birthday. The birthday is displayed in the CV as requested; the About introduction does not display it.

## Generate and publish

Run `python scripts/build_cv.py` with Python, ReportLab, and pypdf. It creates `output/pdf/Kevin_Mercado_CV.pdf`, a matching plain-text `.txt` export, and readable content in `docs/kevin-mercado-cv.md`. If a PDF viewer locks the default export on Windows, add `--output output/pdf/Kevin_Mercado_CV_Professional.pdf` to save a fresh copy. Arial fonts come from Windows.

Render and inspect the exported PDF, then copy that reviewed export to `public/Kevin_Mercado_CV.pdf`. All website download buttons use that public URL. Commit the shared data, generator, readable content, and public PDF, then push to `main` for the existing Vercel deployment. Earlier versions and review captures are under the ignored `review/cv/` directory.

## Content sources and current wording

The original classroom document supplies the confirmed phone number, birthday (January 9, 2005), college entry in 2023, junior high school graduation in 2020-2021, and primary graduation in 2016-2017. The December 2, 2026 supplied resume screenshot adds senior high school graduation in 2022-2023 and the earlier water-refilling and restaurant roles. Education remains undergraduate; no completed degree is claimed.

The screenshot's work details are transcribed as follows:

- Cave Wellspring Water Refilling Station: Water Refiller, January 18 - April 25, 2019.
- Kantana Resto Bar: Waiter / Dishwasher, August 13 - December 29, 2019.
- Dovasugba: Waiter / Dishwasher, December 22, 2020 - February 17, 2021.
- Fry 8: Fryer / Barista / Cashier, February 6 - June 4, 2022. These dates supersede the earlier approximate February 4 - June 18 range.

The previously supplied Head Waiter role at Virtucio Caterers (2023 - present) and Cinias Carnival ticket-sales role (July 18 - August 18, 2026) are retained. The existing confirmed phone number is retained rather than replacing it with the older number in the screenshot. No sales figures, awards, ratings, or extra job duties are invented.

Both About and the CV cover service skills, multitasking, Microsoft Office, and web development. About now introduces Kevin as ready for work and willing to learn. His website title is Web developer. The real mobile-app project descriptions remain accurate to those projects.

Kevin clarified that HerbalAI was a three-member thesis project and he was its project manager. This corrects the earlier solo-project assumption. The resume lists this as academic capstone experience under Education, rather than paid employment. No specific project-management duties or metrics are assumed.

## Layout

The resume uses five sections in this order: Contact Info, Professional Summary, Work Experience, Skills, Education. Its summary is exactly three short lines and targets general entry-level work. Certifications are retained under Education with a bold Certificates subheading. Elementary is used as the school-level label, as requested in the PDF review. The document is a single-column, borderless, one-page US Letter PDF with selectable text, plus a plain-text export. It has no tables, graphics, icons, social links, Curriculum Vitae title, Profile label, or fourth-year introduction.

Bullets start with action verbs and contain only supplied duties. Kevin approved keeping one or two bullets for roles with limited confirmed duties instead of padding them to three to five. Filler such as hardworking and team player was removed. Dates, employers, job titles, phone number, birthday, and educational facts remain grounded in his supplied information.
