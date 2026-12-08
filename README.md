# Behind the Screens

**Live site:** https://lnovilla8.github.io/Behind-The-Screens/

An interactive website showing how Asian American subgroups compare in education, income, tech jobs and tech pay. Asian Americans are usually reported as one group. This site shows each subgroup first, with the combined figure next to it, so visitors can see the differences and draw their own conclusions. It presents data for the public to interpret. It does not rank groups or claim that ethnicity causes any outcome.

A student project for CSE 194 at UC San Diego, Fall 2026, by Nimai Kasibatla and Lawrence Novilla.

## Contact

Designated contact for course staff: **Lawrence Novilla, lnovilla@ucsd.edu**
Second contact: Nimai Kasibatla, nkasibatla@ucsd.edu

Members of the public can report errors or ask questions through [GitHub Issues](https://github.com/lnovilla8/Behind-The-Screens/issues).

## Maintenance

- **Last updated:** December 2026
- **After the course:** the team may update the site when new Census or Pew data is released, but there is no fixed update schedule.
- **Questions or issues:** open a GitHub Issue, or email the contacts above.

## How to run the website

The site is one HTML file with no build step and no dependencies.

**Option 1, live version.** Open https://lnovilla8.github.io/Behind-The-Screens/ in any modern browser (Chrome, Firefox, Safari or Edge).

**Option 2, on your computer.**

1. Download the code. Either run `git clone https://github.com/lnovilla8/Behind-The-Screens.git` in a terminal, or on GitHub click **Code**, then **Download ZIP**, and unzip it.
2. Open the `Behind-The-Screens` folder.
3. Double-click `index.html`. It opens in your default browser, and every chart, table and filter works offline.

**Option 3, local web server (optional).** If your browser blocks local files, run these commands in a terminal:

```
cd Behind-The-Screens
python3 -m http.server 8000
```

Then open http://localhost:8000 in your browser. Press Ctrl+C in the terminal to stop the server.

## Files

| File | What it is |
|---|---|
| `index.html` | The whole website (HTML, CSS and JavaScript in one file). All data is in the `SITE_DATA` object near the top of the `<script>` tag. |
| `Behind_the_Screens_Data.xlsx` | The shared spreadsheet with every number on the site and its source. Tabs: README, Subgroup Data, Tech and STEM, Tech Jobs (ACS), UC Degrees, Coverage, Sources. |
| `analysis/tech_jobs.py` | Our calculation of computer jobs and pay by subgroup from Census microdata. |
| `analysis/uc_degrees.py` | Reads UC degree counts from the UC Information Center dashboards. |

## What is on the site

- Education and income by subgroup (split by subgroup by default, with a combined view)
- Degree rate compared with household income (scatter plot, with a table version)
- Tech jobs and tech pay by subgroup, with margins of error (our own calculation)
- Who makes up Asian American computer workers, and who holds advanced STEM degrees
- University of California degrees by field and by Asian subgroup
- Background on each group
- A searchable guide to 206 ethnic groups and whether U.S. data exists for them
- Limits of the data
- A full sortable data table, 24 sources, and the maintenance and AI notes

## Reproducing the analysis (optional)

You do not need this to view the site. It shows how the tech and UC figures were made.

**Tech jobs and pay (about 15 minutes, 2.2 GB download, 8 GB of memory recommended)**

```
cd analysis
pip install pandas pyarrow numpy
python3 tech_jobs.py
```

The script downloads the 2019–2023 American Community Survey 5-year person file from the Census Bureau, then writes `tech_jobs_results.json` (all estimates) and `tech_jobs_site.json` (the values used in `SITE_DATA.techJobs`). The method is described at the top of the script and on the site under "How we calculated the tech figures".

**UC degrees**

```
cd analysis
pip install playwright
python3 -m playwright install chromium
python3 uc_degrees.py
```

This writes `uc_degrees.json`. UC updates its dashboards, so newer runs may show a later year than the site.

## Updating the data

1. Update the numbers in `Behind_the_Screens_Data.xlsx` (blue numbers come from sources, black numbers are formulas).
2. Open `index.html` and find `SITE_DATA` near the top of the `<script>` tag. Each spreadsheet tab has a matching block (`subgroupData`, `techJobs`, `techAndStem`, `ucDegrees`, `coverage`, `backgrounds`, `sources`).
3. Change the matching values, and add any new sources to both the Sources tab and `sources`.
4. Commit and push. GitHub Pages updates the live site within a few minutes.

## Limitations

The site has a full "Limits of the data" section. In short:

- **Survey estimates have margins of error.** Small groups have small samples, so their figures can be far off. Unreliable tech estimates are left out, not shown as zero.
- **Missing data does not mean a group is absent.** Of the 206 ethnic groups we searched for, most have no separate U.S. data and are counted inside a larger group or as "Other Asian".
- **Sources define groups differently.** Pew counts some groups "alone or in combination" and others "alone"; our tech figures count one origin only. The Chinese figures exclude people who identify as Taiwanese alone.
- **The years differ.** Pew uses 2021–2023, our tech figures use 2019–2023, the STEM degree study uses 2023, and the UC figures use 2024–25 and 2025–26.
- **Household income is not individual pay,** and it depends on household size and where people live.
- **"Computer jobs" means computer occupations,** not everyone in the tech industry.
- **UC does not publish field of study by Asian subgroup,** so the site cannot show which subgroups earn UC computer science degrees.
- **People from West Asia are not counted as Asian** in U.S. federal data, so they do not appear.
- **Do not draw causal conclusions.** The site shows differences between groups. It cannot explain them, and it should not be used to rank groups.

## Sources

The site lists all 24 sources with links, and the Sources tab of the spreadsheet has the same list. Main sources include Pew Research Center's fact sheets on Asian origin groups (2025), AAPI Data (2025), the U.S. Census Bureau's American Community Survey microdata, the University of California Information Center, the Bureau of Labor Statistics, the National Science Board, and Vinluan and Kraus (2026).

## Accessibility

The site has a skip link, keyboard-operable controls with labels, text values on every bar, table versions of the charts, and chart colors with at least 3:1 contrast. It was checked with the axe-core accessibility engine, which found no WCAG 2.2 AA violations.

## AI disclosure

AI tools (Claude and ChatGPT) were used to support this project, including help writing and updating the website code and analysis scripts, processing the Census and UC data, drafting site text, and preparing the presentation slides and transcript. All figures link to their original sources so they can be checked.

## Contributing

Corrections and new data are welcome. Please include a link to the source for any number you add.
