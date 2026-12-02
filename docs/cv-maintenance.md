# CV and profile updates

`lib/profile.json` is the shared source for About copy, contact details, education, work experience, skills, and certifications. Both About and the PDF generator use its experience array and skill groups, so future corrections appear in both places. `lib/cv.json` holds the resume's objective, qualifications summary, and birthday. The birthday is displayed in the CV as requested; the About introduction does not display it.

## Generate and publish

Run `python scripts/build_cv.py` with Python, ReportLab, and pypdf. It creates `output/pdf/Kevin_Mercado_CV.pdf` and readable content in `docs/kevin-mercado-cv.md`. If a PDF viewer locks the default export on Windows, add `--output output/pdf/Kevin_Mercado_CV_Revised.pdf` to save a fresh copy. Arial fonts come from Windows.

Render and inspect the exported PDF, then copy that reviewed export to `public/Kevin_Mercado_CV.pdf`. All website download buttons use that public URL. Commit the shared data, generator, readable content, and public PDF, then push to `main` for the existing Vercel deployment. Earlier versions and review captures are under the ignored `review/cv/` directory.

## Content sources and current wording

The original classroom document supplies the confirmed phone number, birthday (January 9, 2005), college entry in 2023, junior high school graduation in 2020-2021, and primary graduation in 2016-2017. The December 2, 2026 supplied resume screenshot adds senior high school graduation in 2022-2023 and the earlier water-refilling and restaurant roles. Education remains undergraduate; no completed degree is claimed.

The screenshot's work details are transcribed as follows:

- Cave Wellspring Water Refilling Station: Water Refiller, January 18 - April 25, 2019.
- Kantana Resto Bar: Waiter / Dishwasher, August 13 - December 29, 2019.
- Dovasugba: Waiter / Dishwasher, December 22, 2020 - February 17, 2021.
- Fry 8: Fryer / Barista / Cashier, February 6 - June 4, 2022. These dates supersede the earlier approximate February 4 - June 18 range.

The previously supplied Head Waiter role at Virtucio Caterers (2023 - present) and Cinias Carnival ticket-sales role (July 18 - August 18, 2026) are retained. The existing confirmed phone number is retained rather than replacing it with the older number in the screenshot. No sales figures, awards, ratings, or extra job duties are invented.

Both About and the CV cover service skills, teamwork, multitasking, Microsoft Office, and web development. About now introduces Kevin as ready for work and willing to learn. His website title is Web developer. The real mobile-app project descriptions remain accurate to those projects.

## Layout

The resume remains a simple, borderless, one-page US Letter document with a bold name, contact details, birthday, Objective, Summary of Qualifications, Work Experience, Educational Background, Skills, and Certifications. It has no Curriculum Vitae title, social links, Profile label, fourth-year introduction, enclosing box, or photo. The supplied screenshot informs the facts; it does not replace the previously approved borderless format or website design.
