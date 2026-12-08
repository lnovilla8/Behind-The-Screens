# Behind the Screens

An interactive website showing how Asian American subgroups compare in education, income, tech jobs and tech pay. Asian Americans are usually reported as one group. This site shows each subgroup first, with the combined figure next to it, so visitors can see the differences and draw their own conclusions.

A student project for CSE 194 (Race, Gender and Computing) at UC San Diego, Fall 2026.

## Files

- `index.html` is the whole website (HTML, CSS and JavaScript in one file)
- `Behind_the_Screens_Data.xlsx` is the shared spreadsheet with every number on the site and its source

## Sections on the site

- Education and income by subgroup (split by subgroup by default, with a combined view)
- Degree rate compared with household income (scatter plot)
- Tech jobs and tech pay by subgroup, our own calculation from Census microdata
- Advanced STEM degrees
- University of California degrees by field and by Asian subgroup
- Background on each group
- Guide to which ethnic groups have U.S. data
- Limits of the data
- Full sortable data table and sources

## Updating the data

1. Update the numbers in `Behind_the_Screens_Data.xlsx` (blue numbers come from sources, black numbers are formulas)
2. Open `index.html` and find the `SITE_DATA` section near the top of the `<script>` tag
3. Change the matching values there. Each tab of the spreadsheet has a matching block (`subgroupData`, `techJobs`, `techAndStem`, `ucDegrees`, `coverage`, `sources`)
4. Add any new sources to the Sources tab of the spreadsheet and to `sources` in `SITE_DATA`
5. Commit and push, and GitHub Pages will update the live site within a few minutes

The tech figures come from the 2019–2023 American Community Survey 5-year microdata. The method is described on the site and in the Tech Jobs (ACS) tab of the spreadsheet.

## Accessibility

The site has a skip link, labeled controls that work with a keyboard, text values on every bar, table versions of the charts, and a 3:1 or better contrast for chart colors. It was checked with the axe-core accessibility engine with no WCAG 2.2 AA violations found.

## Main sources

Pew Research Center fact sheets on Asian origin groups (2025), AAPI Data (2025), the U.S. Census Bureau's American Community Survey microdata, the University of California Information Center, the Bureau of Labor Statistics, and Vinluan and Kraus (2026). The full list is in the spreadsheet and on the site.

## Contributing

Corrections and new data are welcome. Please include a link to the source for any number you add.
