# Compare citation snapshots from OpenAlex

**Research publishing** · [Watch the animated Workbench lesson](https://originchaindb.com/university/#3809) · [Market Store](https://originchaindb.com/university/animated/market-store/index.html#compare-citation-snapshots-from-openalex)

**Which paper gained the most citations?** A research newsletter highlights recent changes. The paper with the largest lifetime count may have changed very little since the last issue.

Picture two photographs of the same counter taken a week apart. Subtract the earlier reading from the newer one.

## Get the project

Use Python 3.12. The included sample is fictional. You can start with the offline preview without credentials.

```sh
git clone https://github.com/originchaindb/example-compare-citation-snapshots-from-openalex.git
cd example-compare-citation-snapshots-from-openalex
python3 -m venv .venv
source .venv/bin/activate
python run.py --check
```

On Windows activate the environment with `.venv\Scripts\Activate.ps1`. The preview uses SQLite in memory. For the actual OriginChainDB exercise, continue below.

## Sample data

The editable input is [sample.json](sample.json). Each row has a unique `id`.

| id | previous | latest |
| --- | --- | --- |
| A | 12 | 17 |
| B | 100 | 102 |
| C | 7 | 6 |

## Connect OriginChainDB

1. Create or choose a **development** database in [OriginChainDB](https://originchaindb.com/). Open **Connect** and copy its complete HTTPS database URL. Use a database access token that can create, insert into and read the sample table. Leave production data out of the exercise.
2. In a Bash or Zsh terminal, install the [Python SDK](https://github.com/originchaindb/originchaindb-python) and set the connection for this session. Paste the token at the hidden prompt. Keep it out of files and source control.

```sh
python -m pip install -r requirements.txt
export OC_URL='https://replace-with-the-database-address-from-Connect'
printf 'Database token > '
read -rs OC_TOKEN
echo
export OC_TOKEN
python run.py --live --load --check
```

3. The first load creates `unishop.citations` and inserts the sample. Rerun with `python run.py --live --check` to read it without loading again. If a load fails partway, inspect that table first and start the exercise in a fresh sandbox. The script never drops an existing table.
4. To follow along in Workbench instead, open SQL and run [workbench.sql](workbench.sql) one statement at a time. Skip CREATE and INSERT if the sample already exists.

## Read the results

### 1. Inspect the data

```sql
SELECT id, latest
FROM unishop.citations
ORDER BY latest DESC;
```

Sort by the latest totals. Paper B leads with a hundred and two citations.

### 2. Answer the question

```sql
SELECT id, latest - previous AS change_count
FROM unishop.citations
ORDER BY change_count DESC;
```

Sort by the change instead. Paper A gained five. C lost one, perhaps after a data correction. Compare snapshots using the same Open Alex identifier.

```json
[
  {
    "id": "A",
    "change_count": 5
  },
  {
    "id": "B",
    "change_count": 2
  },
  {
    "id": "C",
    "change_count": -1
  }
]
```

[expected.json](expected.json) contains both results captured on OriginChainDB. The check compares row values and counts without requiring a particular display order.

## Take it further

Compare the OriginChainDB sample with a read-only [OpenAlex](https://developers.openalex.org/api-reference/works/get-a-single-work) preview. Set up `OPENALEX_WORK` with a public work identifier such as W2741809807. Keep the same identifier when you compare two snapshots. Run `python explore.py` to see the sample without external calls. Use `python explore.py --fetch` only to request a live preview. The sample tool never uploads the results to your database or sends the practice records to the service. Keep tokens in a private environment. Use a test account and review the provider’s rate and usage limits.

After the connected sample run, leave the environment variables set and run `python explore.py`.

## Try a change

A count measures references in a data source. It cannot tell you the quality of a paper.

Edit a local copy of `sample.json` and run `python run.py`. Leave off `--check` when you change the input. For a new connected run, use a fresh development database. Clear the terminal variables when you finish with `unset OC_TOKEN OC_URL`.
