# University rankings

Read on 2026-12-28 for the 44 universities of the registry of `params.yml`. Nothing here is in the book: how it enters the book or the knowledge base is not decided.

## Sources

Two rankings answered an automated request and two refused it.

- Times Higher Education (THE). The page of each table holds the whole table as data. Read: World University Rankings 2027 (3146 rows) and the three subject tables its subject index links, which are of the 2026 edition: Computer Science (1165 rows), Engineering (1555) and Life Sciences (1211).
- ShanghaiRanking (ARWU). The page of each table prints its first 30 rows and its own code requests the whole table from a data file, which was read. Read: Academic Ranking of World Universities 2026 (1000 rows) and five tables of the Global Ranking of Academic Subjects 2026: Biomedical Engineering (300 rows), Biotechnology (400), Biological Sciences (500), Human Biological Sciences (500) and Computer Science & Engineering (500).
- QS World University Rankings: not read. `www.topuniversities.com` answered 403 with a page that asks for JavaScript and cookies.
- U.S. News Best Global Universities: not read. `www.usnews.com` closed the connection without a response.

The URL of each table is in `urls.tsv`. The copies are in `evidence/rankings/` (outside Git): `raw/` as received, `index.tsv` with one line per request (19 requests), and `text/<copy>.rows.txt` with each table whole, one row per line (place, name, country).

## Results

- `rankings.tsv`: one row for each university and table that lists it, 320 rows, with the name, the country and the place as the table prints them, and the URL of the table.
- `places.md`: the same places as one table, one row per university and one column per table.
- `rankings.py`: the script that requested the pages and wrote both files. It holds, in `NAMES`, the name each ranking prints for each university of the book.

A place is written as the table prints it: `=17` is a tie, `201–250` and `201-300` are bands, `1001+` is the last band, and `Reporter` is the status THE gives a university that sent data and was not ranked.

## Coverage

- In both general tables: 33 of the 44 universities.
- In the THE general table and not in the ARWU one: Litoral, Open University, Quilmes, UIC and UOC.
- In the ARWU general table and not in the THE one: Oregon State, UBA and UTHealth Houston.
- In no table read: Cantabria and UNER.

## Identification

The name a ranking prints is not the name the book uses, so each university was identified by hand and the script fails if a name it expects is in no table. The names that differ from the obvious one:

- Maryland is the College Park campus in both rankings; Rutgers is the New Brunswick campus; Purdue is West Lafayette; Arizona State is "Arizona State University (Tempe)" in THE.
- Northeastern is "Northeastern University, US" in THE and "Northeastern University (Boston)" in ARWU; both rankings also list a university of the same name in China.
- Queen's is the Canadian university in both; both also list Queen's University Belfast.
- UIC is Universitat Internacional de Catalunya, not the University of Illinois Chicago, which both rankings also list.
- UOC is "Open University of Catalonia" in THE; UPM is "Technical University of Madrid" in THE and "Polytechnic University of Madrid" in ARWU.
- NYU is "New York University (NYU)" in the THE general table and "New York University" in its subject tables.

## Limits

- The THE subject tables are of the 2026 edition and its general table of the 2027 edition: the subject index links no 2027 subject table.
- An empty cell says the table does not list the university under the name expected. It was searched by a looser pattern in every table and no other spelling was found.
- A place in a ranking of a whole university says nothing of a distance course or of the unit that offers it.
