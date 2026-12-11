# /// script
# requires-python = ">=3.12,<3.14"
# dependencies = [
#     "marimo==0.25.1",
#     "pandas>=2.2,<4",
#     "numpy>=1.26,<3",
#     "matplotlib>=3.9,<4",
#     "tzdata>=2024.1",
# ]
# ///

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Movie characteristics, IMDb ratings, and voting participation

    ## Title and group

    **SI 618 — Project Milestone 1: data description and manipulation**

    **Group:** 17

    | Member | Name | Uniqname |
    |---|---|---|
    | 1 | Haoyuan Jin | jhaoyuan |
    | 2 | Haoran Shen | michesta |
    """)
    return


@app.cell
def _():
    import marimo as mo

    return (mo,)


@app.cell
def _():
    import csv
    from pathlib import Path

    import matplotlib.pyplot as plt
    import numpy as np
    import pandas as pd

    pd.set_option("display.max_columns", 30)
    pd.set_option("display.width", 150)
    plt.style.use("seaborn-v0_8-whitegrid")
    return Path, csv, np, pd, plt


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---
    ## Overview

    This project examines how movie runtime, genre, voting participation, and release century relate
    to IMDb audience ratings, and how ratings relate to voting participation
    within genres. IMDb's **title.basics** contains movie characteristics but no
    ratings; **title.ratings** contains weighted audience scores and vote counts
    but no movie characteristics. Their one-to-one merge on **tconst** connects
    these complementary measures, enabling comparisons that neither dataset
    supports alone. We study records classified as **movie**, use at least 200
    votes for the main sample, and repeat the summaries at 500 votes to assess
    sensitivity to the sample definition.

    Each movie receives equal weight in our film-level summaries. The published
    IMDb score is itself a weighted audience average. **numVotes** measures IMDb
    voting participation and provides an imperfect indication of attention.
    The project examines movie characteristics and audience response; these
    sources supply no box-office, budget, or critic-rating measures.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---
    ## Research questions

    ### RQ1 — Runtime groups and audience ratings

    **Question.** How do IMDb rating distributions differ among movies lasting
    30–<90, 90–<120, 120–<150, and 150–360 minutes?

    **Columns.** **runtimeMinutes** from basics and **averageRating** from ratings;
    derived **runtime_band**. **numVotes** defines the eligible sample.

    **Answering pattern.** Compare counts, medians, means, and interquartile
    ranges across the four mutually exclusive groups, then repeat at 500 votes.
    Consistently lower ratings in the longer groups would support a descriptive
    decline; similar distributions without a systematic shift would suggest
    little relationship. Higher ratings would contradict the proposed decline.
    Viewer fatigue motivates the question, but the dataset does not measure it.
    A later comparison within genres can assess differences in film composition.

    ### RQ2 — Ratings and voting participation within genres

    **Question.** How does the relationship between audience rating and IMDb
    voting participation vary across Comedy, Horror, Action, Animation, and
    Documentary movies?

    **Columns.** **genres** from basics; **averageRating** and **numVotes** from
    ratings; derived **genre**, **rating_band**, and **log10_votes**.

    **Answering pattern.** Within each genre, examine rating-versus-log-vote
    distributions and median votes in fixed rating bands, together with band
    counts. Rising medians across rating bands would describe higher ratings
    occurring alongside more voting participation. Flat medians would suggest
    little relationship; similar patterns across genres would suggest limited
    genre differences in that relationship. We retain every selected IMDb genre
    label, so a multi-genre movie can appear in several panels. This question
    concerns the rating–participation relationship rather than simply comparing
    genre-average scores.

    ### RQ3 — Release-century differences within genres

    **Question.** How do current IMDb rating distributions differ between
    twentieth-century releases (1901–2000) and twenty-first-century releases
    (2001–2026), and how do those differences vary across the five selected genres?

    **Columns.** **startYear** and **genres** from basics; **averageRating** from
    ratings; derived **release_era** and **genre**. **numVotes** defines eligibility.

    **Answering pattern.** Within each genre, compare century-specific counts,
    rating medians, means, and interquartile ranges, and repeat at 500 votes.
    Consistently higher ratings for older releases would describe an older-film
    advantage in this sample. Similar distributions within each genre would
    suggest little century difference; comparable gaps across genres would
    suggest little variation in that difference. The twenty-first-century window
    ends at the snapshot, so 2026 is incomplete.

    **Interpretation limits.** These are current ratings of older and newer
    releases, not ratings recorded at release. Older-film advantages cannot
    establish nostalgia or changes in historical audience attitudes. Selection
    into IMDb voting, different opportunities to accumulate votes, and genre
    composition can affect the comparisons. Film-average ratings also cannot
    reveal disagreement among individual voters. M1 presents descriptive
    evidence; statistical testing and modelling belong to later milestones.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---
    ## Data sources

    Both files are published by **IMDb** as non-commercial datasets, refreshed
    daily. They are UTF-8, gzip-compressed TSV files with `\N` as the missing-value
    marker. See the [official dataset documentation](https://data.imdb.com/non-commercial-datasets/)
    and the [non-commercial terms](https://help.imdb.com/article/imdb/general-information/can-i-use-imdb-data-in-my-software/G5JTRESSHJBBHTGX).
    Daily updates mean files and counts can change, so we record our snapshot.

    **Complementarity and matching.** Basics describes each title's type, names,
    year, runtime, and genres. Ratings supplies its audience score and vote count.
    `tconst` is the shared identifier; title-string and release-year matching are
    unnecessary. We inspect missing and duplicate identifiers and require a
    one-to-one merge. Raw ratings includes other title types, so its restriction
    to movie identifiers is audited separately from unmatched movie records.

    Information courtesy of IMDb (https://www.imdb.com). Used with permission.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    | Item | Title basics | Title ratings |
    |---|---|---|
    | Dataset | title.basics.tsv.gz | title.ratings.tsv.gz |
    | Publisher | IMDb | IMDb |
    | Download URL | [Official basics file](https://datasets.imdbws.com/title.basics.tsv.gz) | [Official ratings file](https://datasets.imdbws.com/title.ratings.tsv.gz) |
    | Download date | October 11, 2026 | October 11, 2026 |
    | Use conditions | Personal / non-commercial use under IMDb terms | Personal / non-commercial use under IMDb terms |

    The submitted report uses the local files downloaded on October 11, 2026.
    The loading code displays the source used and its recorded download date.
    Later milestones can reuse these files to keep the population consistent.
    If local files are unavailable, **pd.read_csv** reads the official URLs
    directly. Those files are updated daily, so a new run may produce different
    counts and patterns; its access date is reported in the loading output.

    IMDb describes **averageRating** as a weighted audience average with an
    undisclosed weighting formula
    ([IMDb ratings explanation](https://help.imdb.com/article/imdb/track-movies-tv/weighted-average-ratings/GWT2DSBYVT2F25SK)).
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---
    ## Data description

    **Where these summaries come from.** The **Data manipulation** reading
    cells create **basics_scan** and **ratings_scan**, two Python dictionaries
    that store statistics computed from the original files. **rows** adds the
    row counts from every batch; **missing** adds each batch's per-column
    missing counts before filtering. **columns** and **dtypes** record the
    source column counts and the data types used during reading.
    **basics_profile** and **ratings_profile** format these summaries into
    variable-description tables. The merged-data tables describe **df_movies**,
    created by the subsequent cleaning, merging, and vote-filtering steps.

    The required report order places Data description before Data manipulation.
    Marimo runs cells according to their variable dependencies, so the reading
    and preparation cells execute before the tables that use their results.

    The tables describe **both full original files**, retained pre-merge movie
    records, and the final merged dataset. Complete files are scanned in chunks:
    source row counts and missing counts use every record, while non-movie rows
    are not kept in memory. Missingness includes `\N` and empty fields. Raw fields
    are initially strings; intended types and units are listed, and numeric
    fields are explicitly converted later.

    One basics row represents an IMDb title of any type; one ratings row
    represents the aggregate IMDb rating for a title. One final row represents
    a unique matched movie `tconst` meeting the vote threshold. The exploded
    genre table is a temporary plotting view, not the master table.
    """)
    return


@app.cell
def _(
    basics_profile,
    basics_scan,
    df_basics_movies_raw,
    df_ratings_movies_raw,
    pd,
    ratings_profile,
    ratings_scan,
):
    # The read_csv cells in Data manipulation create these full-file summaries.
    source_shapes = pd.DataFrame([
        {"dataset": "Full title.basics source", "rows": basics_scan["rows"], "columns": basics_scan["columns"], "one_row": "One IMDb title, any type"},
        {"dataset": "Full title.ratings source", "rows": ratings_scan["rows"], "columns": ratings_scan["columns"], "one_row": "One title's aggregate rating"},
        {"dataset": "Basics movies before cleaning", "rows": len(df_basics_movies_raw), "columns": df_basics_movies_raw.shape[1], "one_row": "One source movie record"},
        {"dataset": "Ratings for source movie IDs", "rows": len(df_ratings_movies_raw), "columns": df_ratings_movies_raw.shape[1], "one_row": "One rating record linked to a movie ID"},
    ])
    print("\n1. Source sizes and row units")
    print((source_shapes).to_string(index=False, max_rows=None, max_cols=None, max_colwidth=None))
    print("\n2. Full basics: variables and missingness")
    print((basics_profile).to_string(index=False, max_rows=None, max_cols=None, max_colwidth=None))
    print("\n3. Full ratings: variables and missingness")
    print((ratings_profile).to_string(index=False, max_rows=None, max_cols=None, max_colwidth=None))
    return


@app.cell
def _(
    RUNTIME_MAX,
    RUNTIME_MIN,
    describe_frame,
    df_genre_memberships,
    df_movies,
    df_rq1,
    df_rq3,
    pd,
):
    merged_shape = pd.DataFrame([{
        "dataset": "Merged analysis movies", "rows": len(df_movies),
        "columns": df_movies.shape[1], "one_row": "One unique matched movie tconst",
    }])
    merged_profile = describe_frame(df_movies, [
        ("tconst", "identifier", "Unique IMDb title ID / merge key"),
        ("primaryTitle", "text", "Display title"),
        ("titleType", "category", "movie in this analysis"),
        ("startYear", "calendar year", "Release year; RQ3"),
        ("runtimeMinutes", "minutes", "Reported runtime; RQ1"),
        ("genres", "comma-separated categories", "Up to three genre labels; RQ2 and RQ3"),
        ("averageRating", "weighted score, 1–10", "Audience score; all questions"),
        ("numVotes", "votes", "Voting participation; RQ2 and sample eligibility"),
        ("log10_votes", "log10(votes)", "Log-transformed participation; RQ2"),
        ("runtime_band", "category, minutes", "Four non-overlapping runtime ranges; RQ1"),
        ("rating_band", "category, score points", "Fixed rating intervals; RQ2"),
        ("release_era", "category, release century", "1901–2000 or 2001–2026; RQ3"),
    ])
    genre_view_shape = pd.DataFrame([{
        "dataset": "Selected-genre membership view",
        "rows": len(df_genre_memberships),
        "columns": df_genre_memberships.shape[1],
        "one_row": "One unique (tconst, genre) membership; movies can repeat",
    }])
    genre_view_profile = describe_frame(df_genre_memberships, [
        ("genre", "categorical genre label", "One selected label expanded from genres; RQ2 and RQ3"),
    ])
    master_scope_summary = pd.DataFrame([
        {"measure": "Earliest recorded release year", "value": int(df_movies["startYear"].min()), "units": "calendar year"},
        {"measure": "Latest recorded release year", "value": int(df_movies["startYear"].max()), "units": "calendar year"},
        {"measure": "Known runtimes below the RQ1 range", "value": int(df_movies["runtimeMinutes"].lt(RUNTIME_MIN).sum()), "units": "movies"},
        {"measure": "Known runtimes above the RQ1 range", "value": int(df_movies["runtimeMinutes"].gt(RUNTIME_MAX).sum()), "units": "movies"},
        {"measure": "RQ1 eligible movies", "value": len(df_rq1), "units": "unique movies"},
        {"measure": "RQ2 eligible movies", "value": df_genre_memberships["tconst"].nunique(), "units": "unique movies"},
        {"measure": "RQ3 eligible movies", "value": df_rq3["tconst"].nunique(), "units": "unique movies"},
    ])
    print("\n1. Merged dataset size")
    print((merged_shape).to_string(index=False, max_rows=None, max_cols=None, max_colwidth=None))
    print("\n2. Merged variables and missingness")
    print((merged_profile).to_string(index=False, max_rows=None, max_cols=None, max_colwidth=None))
    print("\n3. Release-year and question coverage")
    print((master_scope_summary).to_string(index=False, max_rows=None, max_cols=None, max_colwidth=None))
    print("\n4. Genre membership view size")
    print((genre_view_shape).to_string(index=False, max_rows=None, max_cols=None, max_colwidth=None))
    print("\n5. Genre label type and missingness")
    print((genre_view_profile).to_string(index=False, max_rows=None, max_cols=None, max_colwidth=None))
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    The merged master retains a unique record for each vote-eligible movie.
    The description tables report release-year limits, missing attributes, and
    question-specific sample sizes. Scores and vote counts are required for the
    master, while missing runtime, genre, or year affects only the relevant question.

    Known runtimes outside the study range are distinct from missing runtimes.
    A missing **runtime_band** or **release_era** can reflect a scope exclusion;
    a missing source attribute reflects absent IMDb information. The genre
    membership view preserves all selected tags without duplicating the master.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---
    ## Data manipulation

    ### Loading configuration

    We read the local snapshot when it is available, otherwise the official URL.
    Both files use **pd.read_csv** with a tab separator and gzip compression.
    Chunked reading keeps memory use manageable without sampling any records.
    The following code displays the sources and the chunk size.

    | Setting | Purpose and reason |
    |---|---|
    | **basics_url / ratings_url** | Obtain the two official files cited in Data sources. |
    | **basics_source / ratings_source** | Use a file in `data/`, then a root-folder copy, or the official URL if neither local file exists. |
    | **READ_CHUNK_ROWS** | Limit memory used at once. Every chunk is scanned, so this does not sample the data. |
    """)
    return


@app.cell
def _(Path, pd):
    basics_url = "https://datasets.imdbws.com/title.basics.tsv.gz"
    ratings_url = "https://datasets.imdbws.com/title.ratings.tsv.gz"
    READ_CHUNK_ROWS = 200_000

    basics_local = Path("data/title.basics.tsv.gz")
    if not basics_local.is_file():
        basics_local = Path("title.basics.tsv.gz")
    basics_source = basics_local if basics_local.is_file() else basics_url

    ratings_local = Path("data/title.ratings.tsv.gz")
    if not ratings_local.is_file():
        ratings_local = Path("title.ratings.tsv.gz")
    ratings_source = ratings_local if ratings_local.is_file() else ratings_url

    loading_configuration = pd.DataFrame([
        {"setting": "basics_url", "value": basics_url},
        {"setting": "ratings_url", "value": ratings_url},
        {"setting": "basics_source", "value": str(basics_source)},
        {"setting": "ratings_source", "value": str(ratings_source)},
        {"setting": "READ_CHUNK_ROWS", "value": f"{READ_CHUNK_ROWS:,}"},
    ])
    print("\nLoading configuration")
    print((loading_configuration).to_string(index=False, max_rows=None, max_cols=None, max_colwidth=None))
    return (
        READ_CHUNK_ROWS,
        basics_source,
        basics_url,
        ratings_source,
        ratings_url,
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Research configuration

    The following code displays the thresholds and groups used by the three
    questions. The Decision log evaluates the vote, genre, and missing-attribute
    policies with executed alternatives.

    | Setting | Purpose and reason |
    |---|---|
    | **MIN_VOTES / COMPARISON_MIN_VOTES** | Keep broader movie coverage in the main sample and repeat with a stricter participation requirement. Neither threshold guarantees reliable or unbiased scores. |
    | **RUNTIME_MIN / RUNTIME_MAX** | Define the duration range for RQ1; outside records remain eligible for other questions. |
    | **RUNTIME_CUT_POINTS** | Use prespecified half-hour comparison boundaries rather than measured fatigue thresholds. |
    | **CENTURY_MIN_YEAR / CENTURY_SPLIT_YEAR** | Define the two release-century windows using century boundaries. |
    | **SNAPSHOT_END_YEAR** | End the newer-release window at the snapshot year, which is incomplete. |
    | **SELECTED_GENRES** | Cover varied kinds of films with consistent definitions for RQ2 and RQ3. Keep every selected label, allowing groups to overlap. |
    | **RATING_BINS / RATING_BAND_LABELS** | Use common rating intervals for within-genre participation summaries, with broader endpoint groups and narrower middle groups. |

    Runtime intervals include their lower boundary; the longest also includes
    the maximum eligible runtime. The final score-bin boundary extends slightly
    above the valid maximum so a left-closed interval retains the highest valid
    score. This does not extend the valid score range.
    """)
    return


@app.cell
def _(pd):
    MIN_VOTES = 200
    COMPARISON_MIN_VOTES = 500
    RUNTIME_MIN = 30
    RUNTIME_MAX = 360
    RUNTIME_CUT_POINTS = [90, 120, 150]
    CENTURY_MIN_YEAR = 1901
    CENTURY_SPLIT_YEAR = 2001
    SNAPSHOT_END_YEAR = 2026
    SELECTED_GENRES = ["Comedy", "Horror", "Action", "Animation", "Documentary"]
    RATING_BINS = [1, 4, 5, 6, 7, 8, 10.1]
    RATING_BAND_LABELS = ["1–<4", "4–<5", "5–<6", "6–<7", "7–<8", "8–10"]
    research_configuration = pd.DataFrame([
        {"setting": "MIN_VOTES", "value": str(MIN_VOTES), "units": "votes"},
        {"setting": "COMPARISON_MIN_VOTES", "value": str(COMPARISON_MIN_VOTES), "units": "votes"},
        {"setting": "RUNTIME_MIN", "value": str(RUNTIME_MIN), "units": "minutes"},
        {"setting": "RUNTIME_MAX", "value": str(RUNTIME_MAX), "units": "minutes"},
        {"setting": "RUNTIME_CUT_POINTS", "value": ", ".join(map(str, RUNTIME_CUT_POINTS)), "units": "minutes"},
        {"setting": "CENTURY_MIN_YEAR", "value": str(CENTURY_MIN_YEAR), "units": "calendar year"},
        {"setting": "CENTURY_SPLIT_YEAR", "value": str(CENTURY_SPLIT_YEAR), "units": "calendar year"},
        {"setting": "SNAPSHOT_END_YEAR", "value": str(SNAPSHOT_END_YEAR), "units": "calendar year"},
        {"setting": "SELECTED_GENRES", "value": ", ".join(SELECTED_GENRES), "units": "genre labels"},
        {"setting": "RATING_BINS", "value": ", ".join(map(str, RATING_BINS)), "units": "score boundaries"},
        {"setting": "RATING_BAND_LABELS", "value": ", ".join(RATING_BAND_LABELS), "units": "rating intervals"},
    ])
    print("\nResearch configuration")
    print((research_configuration).to_string(index=False, max_rows=None, max_cols=None, max_colwidth=None))
    return (
        CENTURY_MIN_YEAR,
        CENTURY_SPLIT_YEAR,
        COMPARISON_MIN_VOTES,
        MIN_VOTES,
        RATING_BAND_LABELS,
        RATING_BINS,
        RUNTIME_CUT_POINTS,
        RUNTIME_MAX,
        RUNTIME_MIN,
        SELECTED_GENRES,
        SNAPSHOT_END_YEAR,
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### 1. Read the two datasets with pd.read_csv

    The two code cells below use **pd.read_csv** directly. Its **chunksize**
    argument returns consecutive batches of rows, so a short **for** loop can
    count every source record and accumulate missing values before filtering.
    **pd.concat** then combines the retained movie rows.

    **pd.read_csv** uses a tab separator, gzip compression, and string dtypes.
    **na_values** recognizes IMDb's missing-value marker and empty fields.
    **keep_default_na=False** preserves genuine text such as a title named NA.
    **quoting=csv.QUOTE_NONE** treats quotation marks as title characters in
    these TSV files.

    Missing counts describe the full files. Only movies and their rating
    records are retained in memory. Vote filtering occurs later, so both
    threshold alternatives use the same input.
    """)
    return


@app.cell
def _(pd):
    def source_profile(scan, specifications):
        _records = []
        for _column, _intended_type, _unit, _meaning in specifications:
            _missing = int(scan["missing"][_column])
            _records.append({
                "column": _column, "read_dtype": scan["dtypes"][_column],
                "intended_type": _intended_type, "units": _unit, "meaning": _meaning,
                "missing_count": _missing,
                "missing_pct": round(100 * _missing / scan["rows"], 2) if scan["rows"] else float("nan"),
            })
        return pd.DataFrame(_records)

    def describe_frame(frame, specifications):
        return pd.DataFrame([{
            "column": _column, "dtype": str(frame[_column].dtype), "units": _unit,
            "meaning": _meaning, "missing_count": int(frame[_column].isna().sum()),
            "missing_pct": round(100 * frame[_column].isna().mean(), 2) if len(frame) else float("nan"),
        } for _column, _unit, _meaning in specifications])

    return describe_frame, source_profile


@app.cell
def _(READ_CHUNK_ROWS, basics_source, csv, pd):
    _parts = []
    _total_rows = 0
    _missing = pd.Series(dtype="int64")
    title_type_counts = pd.Series(dtype="int64")

    for _chunk in pd.read_csv(
        basics_source, sep="\t", compression="gzip", encoding="utf-8",
        dtype="string", na_values=[r"\N", ""], keep_default_na=False,
        quoting=csv.QUOTE_NONE, chunksize=READ_CHUNK_ROWS,
    ):
        _total_rows += len(_chunk)
        _missing = _missing.add(_chunk.isna().sum(), fill_value=0)
        title_type_counts = title_type_counts.add(
            _chunk["titleType"].value_counts(dropna=False), fill_value=0
        )
        _parts.append(_chunk.loc[_chunk["titleType"].eq("movie")].copy())

    df_basics_movies_raw = pd.concat(_parts, ignore_index=True)
    # Save the full-file counts accumulated before the movie filter.
    # Every batch has the same source columns and explicitly assigned string types.
    basics_scan = {
        "rows": _total_rows,
        "columns": _chunk.shape[1],
        "missing": _missing.astype("int64"),
        "dtypes": _chunk.dtypes.astype(str),
    }
    title_type_counts = title_type_counts.sort_values(ascending=False).astype("int64")
    del _parts, _chunk

    print(f"Full basics: {basics_scan['rows']:,} rows × {basics_scan['columns']} columns")
    print(f"titleType == movie: {len(df_basics_movies_raw):,} retained")
    print(f"Non-movie rows removed: {basics_scan['rows'] - len(df_basics_movies_raw):,}")
    print("\nTitle types in the complete source:")
    print(title_type_counts.to_string())
    print("\nFirst movie records:")
    print(df_basics_movies_raw.head(3).to_string(index=False))
    return basics_scan, df_basics_movies_raw


@app.cell
def _(READ_CHUNK_ROWS, csv, df_basics_movies_raw, pd, ratings_source):
    _parts = []
    _total_rows = 0
    _missing = pd.Series(dtype="int64")
    _movie_ids = df_basics_movies_raw["tconst"].dropna()

    for _chunk in pd.read_csv(
        ratings_source, sep="\t", compression="gzip", encoding="utf-8",
        dtype="string", na_values=[r"\N", ""], keep_default_na=False,
        quoting=csv.QUOTE_NONE, chunksize=READ_CHUNK_ROWS,
    ):
        _total_rows += len(_chunk)
        _missing = _missing.add(_chunk.isna().sum(), fill_value=0)
        _parts.append(_chunk.loc[_chunk["tconst"].isin(_movie_ids)].copy())

    df_ratings_movies_raw = pd.concat(_parts, ignore_index=True)
    # Save full-file counts before retaining only ratings linked to movie IDs.
    ratings_scan = {
        "rows": _total_rows,
        "columns": _chunk.shape[1],
        "missing": _missing.astype("int64"),
        "dtypes": _chunk.dtypes.astype(str),
    }
    del _parts, _chunk, _movie_ids

    print(f"Full ratings: {ratings_scan['rows']:,} rows × {ratings_scan['columns']} columns")
    print(f"Ratings for source movie IDs: {len(df_ratings_movies_raw):,}")
    print(f"Other IDs not retained: {ratings_scan['rows'] - len(df_ratings_movies_raw):,}")
    print("\nFirst movie rating records:")
    print(df_ratings_movies_raw.head(3).to_string(index=False))
    return df_ratings_movies_raw, ratings_scan


@app.cell
def _(Path, basics_source, basics_url, pd, ratings_source, ratings_url):
    _records = []
    for _name, _url, _source in [
        ("title.basics.tsv.gz", basics_url, basics_source),
        ("title.ratings.tsv.gz", ratings_url, ratings_source),
    ]:
        _date = "Not recorded for this local file"
        if isinstance(_source, Path):
            _date_file = Path(str(_source) + ".download.json")
            if _date_file.is_file():
                _date = pd.read_json(
                    _date_file, typ="series", convert_dates=False
                ).get("downloaded_at", _date)
            _date_type = "Recorded local download"
        else:
            _date = pd.Timestamp.now(tz="America/New_York").isoformat()
            _date_type = "Official URL accessed for this run"
        _records.append({
            "dataset": _name, "url": _url, "read_from": str(_source),
            "download_or_access_date": _date, "date_type": _date_type,
            "use_conditions": "IMDb personal / non-commercial terms",
        })
    snapshot_metadata = pd.DataFrame(_records)
    print("\nData sources and recorded dates")
    print((snapshot_metadata).to_string(index=False, max_rows=None, max_cols=None, max_colwidth=None))
    return


@app.cell
def _(
    basics_scan,
    df_basics_movies_raw,
    df_ratings_movies_raw,
    ratings_scan,
    source_profile,
):
    if df_basics_movies_raw is None or df_ratings_movies_raw is None:
        raise RuntimeError("Analysis is paused until both official datasets load successfully.")
    _required_basics = ["tconst", "titleType", "primaryTitle", "startYear", "runtimeMinutes", "genres"]
    _required_ratings = ["tconst", "averageRating", "numVotes"]
    _missing = [f"basics.{_c}" for _c in _required_basics if _c not in df_basics_movies_raw]
    _missing += [f"ratings.{_c}" for _c in _required_ratings if _c not in df_ratings_movies_raw]
    if _missing:
        raise ValueError(f"Required fields missing: {_missing}. Check schemas.")
    basics_profile = source_profile(basics_scan, [
        ("tconst", "string", "identifier", "Unique title ID / merge key"),
        ("titleType", "category", "title format", "Used to select movies"),
        ("primaryTitle", "string", "text", "Display title"),
        ("startYear", "integer", "calendar year", "Release year; RQ3"),
        ("runtimeMinutes", "numeric", "minutes", "Primary runtime; RQ1"),
        ("genres", "string list", "up to three genre labels", "Genre memberships; RQ2 and RQ3"),
    ])
    ratings_profile = source_profile(ratings_scan, [
        ("tconst", "string", "identifier", "Unique title ID / merge key"),
        ("averageRating", "float", "weighted score, 1–10", "Audience rating; all questions"),
        ("numVotes", "integer", "votes", "Voting participation; RQ2 and eligibility"),
    ])
    return basics_profile, ratings_profile


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### 2. Convert numeric fields and check values and identifiers

    The source missing-value marker is converted during reading. Numeric fields
    use **pd.to_numeric(errors="coerce")**, with conversion failures recorded.
    Nonpositive runtimes, implausible or fractional years, out-of-range scores,
    and nonpositive or fractional vote counts become missing. The broad year
    validation precedes RQ3's narrower century scope.

    Missing or malformed **tconst** values and every copy of a duplicate
    identifier are excluded before enforcing a one-to-one merge. Movies with
    missing year, genre, or runtime remain in the master. An unusually long or
    short runtime need not be a data error, so duration exclusions apply to RQ1.

    The main and stricter vote rules use the same matched source. They reduce
    low-participation coverage without establishing rating reliability,
    normality, or freedom from selection bias.
    """)
    return


@app.cell
def _(
    basics_scan,
    df_basics_movies_raw,
    df_ratings_movies_raw,
    np,
    pd,
    ratings_scan,
):
    df_basics_values = df_basics_movies_raw.copy()
    df_ratings_values = df_ratings_movies_raw.copy()
    _quality_rows = []
    for _frame, _name, _columns in [
        (df_basics_values, "basics", ["startYear", "runtimeMinutes"]),
        (df_ratings_values, "ratings", ["averageRating", "numVotes"]),
    ]:
        for _column in _columns:
            _raw = _frame[_column]
            _numeric = pd.to_numeric(_raw, errors="coerce").astype("float64")
            _conversion_failures = _raw.notna() & _numeric.isna()
            if _column == "startYear":
                _bad = _numeric.notna() & (~_numeric.between(1800, 2100) | _numeric.ne(_numeric.round()))
            elif _column == "runtimeMinutes":
                _bad = _numeric.notna() & ((_numeric <= 0) | ~np.isfinite(_numeric))
            elif _column == "averageRating":
                _bad = _numeric.notna() & ~_numeric.between(1, 10)
            else:
                _bad = _numeric.notna() & ((_numeric < 1) | ~np.isfinite(_numeric) | _numeric.ne(_numeric.round()))
            _frame[_column] = _numeric.mask(_bad)
            _quality_rows.append({
                "dataset": _name, "column": _column, "source_missing": int(_raw.isna().sum()),
                "conversion_failures": int(_conversion_failures.sum()), "invalid_to_missing": int(_bad.sum()),
                "missing_after_cleaning": int(_frame[_column].isna().sum()),
            })
    df_basics_values["startYear"] = df_basics_values["startYear"].astype("Int64")
    df_ratings_values["numVotes"] = df_ratings_values["numVotes"].astype("Int64")
    _basics_keyed = df_basics_values.loc[df_basics_values["tconst"].str.fullmatch(r"tt\d+", na=False)].copy()
    _ratings_keyed = df_ratings_values.loc[df_ratings_values["tconst"].str.fullmatch(r"tt\d+", na=False)].copy()
    _basics_duplicates = _basics_keyed.duplicated("tconst", keep=False)
    _ratings_duplicates = _ratings_keyed.duplicated("tconst", keep=False)
    df_basics_clean = _basics_keyed.loc[~_basics_duplicates].copy()
    df_ratings_clean = _ratings_keyed.loc[~_ratings_duplicates].copy()
    cleaning_audit = pd.DataFrame([
        {"dataset": "basics", "step": "Select titleType == movie during scan", "rows_before": basics_scan["rows"], "rows_after": len(df_basics_movies_raw)},
        {"dataset": "basics", "step": "Clean numeric attributes; retain rows", "rows_before": len(df_basics_movies_raw), "rows_after": len(df_basics_values)},
        {"dataset": "basics", "step": "Remove missing / malformed tconst", "rows_before": len(df_basics_values), "rows_after": len(_basics_keyed)},
        {"dataset": "basics", "step": "Exclude all duplicate tconst records", "rows_before": len(_basics_keyed), "rows_after": len(df_basics_clean)},
        {"dataset": "ratings", "step": "Restrict full source to movie IDs", "rows_before": ratings_scan["rows"], "rows_after": len(df_ratings_movies_raw)},
        {"dataset": "ratings", "step": "Clean scores / votes; retain rows", "rows_before": len(df_ratings_movies_raw), "rows_after": len(df_ratings_values)},
        {"dataset": "ratings", "step": "Remove missing / malformed tconst", "rows_before": len(df_ratings_values), "rows_after": len(_ratings_keyed)},
        {"dataset": "ratings", "step": "Exclude all duplicate tconst records", "rows_before": len(_ratings_keyed), "rows_after": len(df_ratings_clean)},
    ])
    cleaning_audit["rows_removed"] = cleaning_audit["rows_before"] - cleaning_audit["rows_after"]
    numeric_quality = pd.DataFrame(_quality_rows)
    quality_summary = pd.DataFrame([
        {"check": "Numeric conversion failures", "count": int(numeric_quality["conversion_failures"].sum())},
        {"check": "Invalid numeric values converted to missing", "count": int(numeric_quality["invalid_to_missing"].sum())},
        {"check": "Rows excluded by identifier and duplicate checks", "count": int(cleaning_audit.loc[cleaning_audit["step"].str.contains("tconst"), "rows_removed"].sum())},
    ])
    print("\n1. Numeric quality checks on retained movie records")
    print((numeric_quality).to_string(index=False, max_rows=None, max_cols=None, max_colwidth=None))
    print("\n2. Summary of numeric and identifier checks")
    print((quality_summary).to_string(index=False, max_rows=None, max_cols=None, max_colwidth=None))
    print("\n3. Rows surviving each cleaning step")
    print((cleaning_audit).to_string(index=False, max_rows=None, max_cols=None, max_colwidth=None))
    return df_basics_clean, df_ratings_clean


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    The quality tables show no conversion failures or invalid numeric values
    among the retained movie records, and identifier checks remove no records.
    The coverage loss at this stage comes from selecting movies instead of
    other title formats. Missing source attributes remain available for
    question-specific handling. Sequential counts avoid adding overlapping problems.

    ### 3. Merge on tconst and report coverage on both sides

    An outer identifier audit records matched and unmatched movie counts.
    The inner join supplies paired attributes and ratings, with
    **validate="one_to_one"** guarding against duplicate-key multiplication.

    Ratings outside the original basics movie-ID set were removed during
    scanning. They can represent other title types or IDs absent from that
    snapshot and are separate from the eligible-movie coverage audit.
    """)
    return


@app.cell
def _(df_basics_clean, df_ratings_clean, pd):
    _coverage = df_basics_clean[["tconst"]].merge(
        df_ratings_clean[["tconst"]], on="tconst", how="outer", indicator=True, validate="one_to_one",
    )
    n_matched = int(_coverage["_merge"].eq("both").sum())
    n_basics_unmatched = int(_coverage["_merge"].eq("left_only").sum())
    n_ratings_unmatched = int(_coverage["_merge"].eq("right_only").sum())
    df_merged_all = df_basics_clean.merge(df_ratings_clean, on="tconst", how="inner", validate="one_to_one")
    df_left_alternative = df_basics_clean.merge(
        df_ratings_clean, on="tconst", how="left", indicator=True, validate="one_to_one",
    )
    merge_audit = pd.DataFrame([
        {"measure": "Eligible basics movies", "rows": len(df_basics_clean)},
        {"measure": "Eligible movie ratings", "rows": len(df_ratings_clean)},
        {"measure": "Matched IDs / inner-join rows before vote threshold", "rows": n_matched},
        {"measure": "Unmatched basics movie IDs", "rows": n_basics_unmatched},
        {"measure": "Unmatched eligible movie rating IDs", "rows": n_ratings_unmatched},
        {"measure": "Executed basics-left-join rows", "rows": len(df_left_alternative)},
    ])
    if n_matched == 0:
        raise ValueError("No movie IDs matched. Check snapshots, schemas, and ID cleaning.")
    merge_coverage = pd.DataFrame([{
        "eligible_basics_movies": len(df_basics_clean),
        "matched_movie_ids": n_matched,
        "matched_basics_pct": round(100 * n_matched / len(df_basics_clean), 2),
        "unmatched_basics_ids": n_basics_unmatched,
        "unmatched_eligible_rating_ids": n_ratings_unmatched,
    }])
    print("\n1. Merge counts")
    print((merge_audit).to_string(index=False, max_rows=None, max_cols=None, max_colwidth=None))
    print("\n2. Matching coverage")
    print((merge_coverage).to_string(index=False, max_rows=None, max_cols=None, max_colwidth=None))
    print("\n3. Examples of unmatched basics movie records")
    print((df_left_alternative.loc[
                df_left_alternative["_merge"].eq("left_only"),
                ["tconst", "primaryTitle", "startYear"]
            ].head(10)).to_string(index=False, max_rows=None, max_cols=None, max_colwidth=None))
    print("\n4. Examples of matched movie records")
    print((df_merged_all[[
                "tconst", "primaryTitle", "startYear", "runtimeMinutes",
                "averageRating", "numVotes"
            ]].head(10)).to_string(index=False, max_rows=None, max_cols=None, max_colwidth=None))
    return (df_merged_all,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    The coverage tables show that many basics movies have no eligible rating
    record. No eligible movie-rating IDs remain unmatched after the earlier
    movie-ID restriction; this does not describe the full ratings source.

    A left join retains unrated movies, but they cannot contribute to the rating
    comparisons. The research population is consequently matched, rated movies
    with sufficient IMDb participation. Separately published snapshots can also
    contribute to unmatched records; the audit cannot identify every reason for
    an absent rating.

    ### 4. Compare voting thresholds and construct the master dataset
    """)
    return


@app.cell
def _(COMPARISON_MIN_VOTES, MIN_VOTES, df_merged_all, pd):
    df_all_votes = df_merged_all.dropna(subset=["averageRating", "numVotes"]).copy()
    df_all_votes = df_all_votes.loc[df_all_votes["numVotes"].ge(1)].copy()
    df_vote_filtered = df_all_votes.loc[df_all_votes["numVotes"].ge(MIN_VOTES)].copy()
    df_vote_strict = df_all_votes.loc[df_all_votes["numVotes"].ge(COMPARISON_MIN_VOTES)].copy()
    _low_vote = df_all_votes.loc[df_all_votes["numVotes"].lt(MIN_VOTES)]
    _five_ten_vote = df_all_votes.loc[df_all_votes["numVotes"].between(5, 10)]
    _records = []
    for _label, _data in [
        (f"Main sample: votes ≥{MIN_VOTES:,}", df_vote_filtered),
        (f"Stricter alternative: votes ≥{COMPARISON_MIN_VOTES:,}", df_vote_strict),
        ("Source context: all valid rated movies", df_all_votes),
        (f"Excluded low-vote subset: 1–{MIN_VOTES - 1:,}", _low_vote),
        ("Diagnostic subset: 5–10 votes", _five_ten_vote),
    ]:
        _ratings = _data["averageRating"]
        _records.append({
            "sample": _label, "n": len(_data), "rating_mean": _ratings.mean(),
            "rating_median": _ratings.median(), "rating_std": _ratings.std(),
            "rating_variance": _ratings.var(),
            "exact_1_or_10_pct": 100 * _ratings.isin([1.0, 10.0]).mean() if len(_data) else float("nan"),
        })
    vote_comparison = pd.DataFrame(_records)
    vote_audit = pd.DataFrame([
        {"step": "Merged movie IDs", "rows_before": len(df_merged_all), "rows_after": len(df_merged_all)},
        {"step": "Valid rating and positive vote count", "rows_before": len(df_merged_all), "rows_after": len(df_all_votes)},
        {"step": f"Apply numVotes ≥{MIN_VOTES:,}", "rows_before": len(df_all_votes), "rows_after": len(df_vote_filtered)},
        {"step": f"Alternative branch: numVotes ≥{COMPARISON_MIN_VOTES:,}", "rows_before": len(df_all_votes), "rows_after": len(df_vote_strict)},
    ])
    vote_audit["rows_removed"] = vote_audit["rows_before"] - vote_audit["rows_after"]
    vote_comparison["share_of_valid_rated_movies_pct"] = (
        100 * vote_comparison["n"] / len(df_all_votes)
    )
    vote_rule_effect = pd.DataFrame([{
        "main_minimum_votes": MIN_VOTES,
        "alternative_minimum_votes": COMPARISON_MIN_VOTES,
        "main_movies": len(df_vote_filtered),
        "alternative_movies": len(df_vote_strict),
        "additional_movies_removed": len(df_vote_filtered) - len(df_vote_strict),
        "main_sample_removed_pct": 100 * (
            len(df_vote_filtered) - len(df_vote_strict)
        ) / len(df_vote_filtered),
    }])
    print("\n1. Vote-threshold row audit")
    print((vote_audit).to_string(index=False, max_rows=None, max_cols=None, max_colwidth=None))
    print("\n2. Executed thresholds and source-context diagnostics")
    print((vote_comparison.round(4)).to_string(index=False, max_rows=None, max_cols=None, max_colwidth=None))
    print("\n3. Vote-rule coverage effect")
    print((vote_rule_effect.round(3)).to_string(index=False, max_rows=None, max_cols=None, max_colwidth=None))
    return (
        df_all_votes,
        df_vote_filtered,
        df_vote_strict,
        vote_comparison,
        vote_rule_effect,
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    The stricter vote rule substantially reduces coverage and shifts the sample
    toward higher ratings, with slightly less across-film spread. Endpoint
    scores are rare under both rules. The comparison tables show the retained
    fractions and changes in sample size and rating summaries. A smaller
    across-film spread does not estimate uncertainty in individual ratings.

    ### 5. Derive variables, reshape genres, and construct question subsets

    **log10_votes** compresses uneven participation counts for RQ2.
    **rating_band** uses the fixed intervals shown in the configuration output.
    **runtime_band** uses the four duration groups, retaining the maximum
    eligible runtime. **release_era** distinguishes the specified century
    windows and leaves other or unknown years unclassified.

    We split the comma-separated **genres** field into a membership view and
    keep every selected label. A film can contribute once to each of several
    genres, while **df_movies** remains one row per movie. The same membership
    definitions support RQ2 and RQ3.
    """)
    return


@app.cell
def _(
    CENTURY_MIN_YEAR,
    CENTURY_SPLIT_YEAR,
    RATING_BAND_LABELS,
    RATING_BINS,
    RUNTIME_CUT_POINTS,
    RUNTIME_MAX,
    RUNTIME_MIN,
    SELECTED_GENRES,
    SNAPSHOT_END_YEAR,
    df_vote_filtered,
    df_vote_strict,
    np,
    pd,
):
    era_labels = [
        f"{CENTURY_MIN_YEAR}–{CENTURY_SPLIT_YEAR - 1}",
        f"{CENTURY_SPLIT_YEAR}–{SNAPSHOT_END_YEAR}",
    ]
    runtime_labels = [
        f"{RUNTIME_MIN}–<{RUNTIME_CUT_POINTS[0]} min",
        f"{RUNTIME_CUT_POINTS[0]}–<{RUNTIME_CUT_POINTS[1]} min",
        f"{RUNTIME_CUT_POINTS[1]}–<{RUNTIME_CUT_POINTS[2]} min",
        f"{RUNTIME_CUT_POINTS[2]}–{RUNTIME_MAX} min",
    ]

    def prepare_movies(frame):
        _movies = frame.copy()
        _movies["log10_votes"] = np.log10(_movies["numVotes"].astype("float64"))
        _runtime = _movies["runtimeMinutes"].where(
            _movies["runtimeMinutes"].between(RUNTIME_MIN, RUNTIME_MAX)
        )
        # Mask first so exactly 360 is included but larger runtimes are excluded.
        _movies["runtime_band"] = pd.cut(
            _runtime, bins=[RUNTIME_MIN, *RUNTIME_CUT_POINTS, np.inf],
            labels=runtime_labels, right=False,
        )
        _movies["rating_band"] = pd.cut(
            _movies["averageRating"], bins=RATING_BINS,
            labels=RATING_BAND_LABELS, right=False,
        )
        _movies["release_era"] = pd.Series(
            pd.NA, index=_movies.index, dtype="string"
        )
        for _label, _lower, _upper in [
            (era_labels[0], CENTURY_MIN_YEAR, CENTURY_SPLIT_YEAR - 1),
            (era_labels[1], CENTURY_SPLIT_YEAR, SNAPSHOT_END_YEAR),
        ]:
            _mask = _movies["startYear"].between(_lower, _upper).fillna(False)
            _movies.loc[_mask, "release_era"] = _label
        return _movies

    def expand_selected_genres(frame):
        _available = frame.dropna(subset=["genres"])
        _memberships = _available.assign(
            genre=_available["genres"].str.split(",")
        ).explode("genre")
        _memberships["genre"] = _memberships["genre"].astype("string").str.strip()
        return _memberships.loc[
            _memberships["genre"].isin(SELECTED_GENRES)
        ].drop_duplicates(["tconst", "genre"]).copy()

    df_movies = prepare_movies(df_vote_filtered)
    df_movies_strict = prepare_movies(df_vote_strict)
    df_rq1 = df_movies.loc[df_movies["runtime_band"].notna()].copy()
    df_genre_memberships = expand_selected_genres(df_movies)
    df_genre_strict = expand_selected_genres(df_movies_strict)
    df_rq3 = df_genre_memberships.dropna(subset=["release_era"]).copy()
    df_rq3_strict = df_genre_strict.dropna(subset=["release_era"]).copy()
    _global_mask = (
        df_movies["runtime_band"].notna()
        & df_movies["genres"].notna()
        & df_movies["release_era"].notna()
    )
    df_global_complete = df_movies.loc[_global_mask].copy()
    df_global_genres = expand_selected_genres(df_global_complete)
    _runtime_known = df_movies.dropna(subset=["runtimeMinutes"])
    _runtime_above_min = _runtime_known.loc[
        _runtime_known["runtimeMinutes"].ge(RUNTIME_MIN)
    ]
    _genre_known = df_movies.dropna(subset=["genres"])
    _rq2_movies = df_movies.loc[
        df_movies["tconst"].isin(df_genre_memberships["tconst"])
    ]
    _rq3_known_year = _rq2_movies.dropna(subset=["startYear"])
    _rq3_after_min = _rq3_known_year.loc[
        _rq3_known_year["startYear"].ge(CENTURY_MIN_YEAR)
    ]
    question_audit = pd.DataFrame([
        {"branch": "Master", "step": "Add four derived variables", "rows_before": len(df_vote_filtered), "rows_after": len(df_movies)},
        {"branch": "RQ1", "step": "Require known runtime", "rows_before": len(df_movies), "rows_after": len(_runtime_known)},
        {"branch": "RQ1", "step": f"Require runtime ≥{RUNTIME_MIN}", "rows_before": len(_runtime_known), "rows_after": len(_runtime_above_min)},
        {"branch": "RQ1", "step": f"Require runtime ≤{RUNTIME_MAX}", "rows_before": len(_runtime_above_min), "rows_after": len(df_rq1)},
        {"branch": "RQ2", "step": "Require known genres", "rows_before": len(df_movies), "rows_after": len(_genre_known)},
        {"branch": "RQ2", "step": "Keep at least one selected genre", "rows_before": len(_genre_known), "rows_after": len(_rq2_movies)},
        {"branch": "RQ3", "step": "Selected-genre movies: require known year", "rows_before": len(_rq2_movies), "rows_after": len(_rq3_known_year)},
        {"branch": "RQ3", "step": f"Require year ≥{CENTURY_MIN_YEAR}", "rows_before": len(_rq3_known_year), "rows_after": len(_rq3_after_min)},
        {"branch": "RQ3", "step": f"Require year ≤{SNAPSHOT_END_YEAR}", "rows_before": len(_rq3_after_min), "rows_after": df_rq3["tconst"].nunique()},
        {"branch": "Alternative", "step": "Global runtime, genre, and century availability", "rows_before": len(df_movies), "rows_after": len(df_global_complete)},
    ])
    question_audit["rows_removed"] = question_audit["rows_before"] - question_audit["rows_after"]
    membership_audit = pd.DataFrame([
        {"subset": "RQ2: selected genres", "unique_movies": df_genre_memberships["tconst"].nunique(), "genre_membership_rows": len(df_genre_memberships)},
        {"subset": "RQ3: selected genres and century windows", "unique_movies": df_rq3["tconst"].nunique(), "genre_membership_rows": len(df_rq3)},
    ])
    _membership_counts = df_genre_memberships.groupby("tconst")["genre"].nunique()
    genre_membership_counts = pd.DataFrame([{
        "unique_movies": df_genre_memberships["tconst"].nunique(),
        "membership_rows": len(df_genre_memberships),
        "movies_with_multiple_selected_labels": int(_membership_counts.gt(1).sum()),
    }])
    century_scope_counts = pd.DataFrame([{
        "master_movies": len(df_movies),
        "missing_year": int(df_movies["startYear"].isna().sum()),
        "before_century_window": int(df_movies["startYear"].lt(CENTURY_MIN_YEAR).sum()),
        "after_snapshot_year": int(df_movies["startYear"].gt(SNAPSHOT_END_YEAR).sum()),
        "eligible_century_movies_all_genres": int(df_movies["release_era"].notna().sum()),
    }])
    print("\n1. Question-specific filters: unique movie counts")
    print((question_audit).to_string(index=False, max_rows=None, max_cols=None, max_colwidth=None))
    print("\n2. Genre reshaping: unique movies and memberships")
    print((membership_audit).to_string(index=False, max_rows=None, max_cols=None, max_colwidth=None))
    print("\n3. Movies with multiple selected genre labels")
    print((genre_membership_counts).to_string(index=False, max_rows=None, max_cols=None, max_colwidth=None))
    print("\n4. Century-scope exclusions across the master table")
    print((century_scope_counts).to_string(index=False, max_rows=None, max_cols=None, max_colwidth=None))
    print("\n5. Main master table: example rows")
    print((df_movies[[
            "tconst", "primaryTitle", "startYear", "runtimeMinutes", "genres",
            "averageRating", "numVotes", "log10_votes", "runtime_band",
            "rating_band", "release_era",
        ]].head(5)).to_string(index=False, max_rows=None, max_cols=None, max_colwidth=None))
    return (
        df_genre_memberships,
        df_genre_strict,
        df_global_complete,
        df_global_genres,
        df_movies,
        df_movies_strict,
        df_rq1,
        df_rq3,
        df_rq3_strict,
        era_labels,
        prepare_movies,
        runtime_labels,
    )


@app.cell
def _(
    COMPARISON_MIN_VOTES,
    MIN_VOTES,
    SELECTED_GENRES,
    df_all_votes,
    df_genre_memberships,
    df_genre_strict,
    df_global_complete,
    df_global_genres,
    df_movies,
    df_movies_strict,
    df_rq1,
    df_rq3,
    df_rq3_strict,
    era_labels,
    pd,
    prepare_movies,
):
    _first = df_movies.dropna(subset=["genres"]).copy()
    _first["genre"] = _first["genres"].str.split(",").str[0].str.strip()
    df_genre_first = _first.loc[_first["genre"].isin(SELECTED_GENRES)].copy()
    _alternatives = pd.concat([
        df_genre_memberships.assign(genre_policy="All selected labels"),
        df_genre_first.assign(genre_policy="First listed label only"),
    ], ignore_index=True)
    genre_alternative_comparison = _alternatives.groupby(
        ["genre_policy", "genre"]
    ).agg(
        n_movies=("tconst", "nunique"),
        rating_median=("averageRating", "median"),
        median_votes=("numVotes", "median"),
    ).reset_index()
    _global_ids = set(df_global_complete["tconst"])
    global_losses = pd.DataFrame([
        {"question": "RQ1: runtime", "question_specific_movies": len(df_rq1), "global_filter_movies": int(df_rq1["tconst"].isin(_global_ids).sum())},
        {"question": "RQ2: selected genres", "question_specific_movies": df_genre_memberships["tconst"].nunique(), "global_filter_movies": df_global_genres["tconst"].nunique()},
        {"question": "RQ3: selected genres and century", "question_specific_movies": df_rq3["tconst"].nunique(), "global_filter_movies": df_global_genres["tconst"].nunique()},
    ])
    global_losses["additional_movies_removed"] = (
        global_losses["question_specific_movies"] - global_losses["global_filter_movies"]
    )
    question_sample_sizes = pd.DataFrame([
        {
            "minimum_votes": _threshold, "master_movies": len(_movies),
            "rq1_movies": int(_movies["runtime_band"].notna().sum()),
            "rq2_unique_movies": _genre["tconst"].nunique(),
            "rq2_memberships": len(_genre),
            "rq3_unique_movies": _rq3["tconst"].nunique(),
            "rq3_memberships": len(_rq3),
        }
        for _threshold, _movies, _genre, _rq3 in [
            (MIN_VOTES, df_movies, df_genre_memberships, df_rq3),
            (COMPARISON_MIN_VOTES, df_movies_strict, df_genre_strict, df_rq3_strict),
        ]
    ])
    _source_centuries = prepare_movies(df_all_votes)
    _coverage_rows = []
    for _era in era_labels:
        _source_n = int(_source_centuries["release_era"].eq(_era).sum())
        for _threshold, _movies in [
            (MIN_VOTES, df_movies), (COMPARISON_MIN_VOTES, df_movies_strict)
        ]:
            _retained = int(_movies["release_era"].eq(_era).sum())
            _coverage_rows.append({
                "release_era": _era, "minimum_votes": _threshold,
                "matched_rated_movies_before_threshold": _source_n,
                "movies_retained": _retained,
                "retained_pct": round(100 * _retained / _source_n, 2),
            })
    century_coverage = pd.DataFrame(_coverage_rows)
    _all_genre_unique = df_genre_memberships["tconst"].nunique()
    genre_policy_coverage = pd.DataFrame([
        {
            "genre_policy": _policy,
            "unique_movies": _frame["tconst"].nunique(),
            "membership_rows": len(_frame),
            "unique_movies_removed_vs_all_labels": (
                _all_genre_unique - _frame["tconst"].nunique()
            ),
        }
        for _policy, _frame in [
            ("All selected labels", df_genre_memberships),
            ("First listed label only", df_genre_first),
        ]
    ])
    global_filter_coverage = pd.DataFrame([{
        "master_movies": len(df_movies),
        "global_complete_movies": len(df_global_complete),
        "movies_removed": len(df_movies) - len(df_global_complete),
    }])
    print("\n1. Question coverage under both vote thresholds")
    print((question_sample_sizes).to_string(index=False, max_rows=None, max_cols=None, max_colwidth=None))
    print("\n2. Vote-threshold coverage by century: all movie genres")
    print((century_coverage).to_string(index=False, max_rows=None, max_cols=None, max_colwidth=None))
    print("\n3. Genre-policy coverage: all labels versus first label")
    print((genre_policy_coverage).to_string(index=False, max_rows=None, max_cols=None, max_colwidth=None))
    print("\n4. Per-genre alternative comparison")
    print((genre_alternative_comparison.round(2)).to_string(index=False, max_rows=None, max_cols=None, max_colwidth=None))
    print("\n5. Global complete-case filter coverage")
    print((global_filter_coverage).to_string(index=False, max_rows=None, max_cols=None, max_colwidth=None))
    print("\n6. Question-specific versus global filtering")
    print((global_losses).to_string(index=False, max_rows=None, max_cols=None, max_colwidth=None))
    return (
        genre_alternative_comparison,
        genre_policy_coverage,
        global_filter_coverage,
        global_losses,
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    The membership and coverage tables distinguish unique films from genre
    memberships. Movies with several selected labels appear in multiple
    groups, so adding group totals does not give a unique-film count.
    IMDb's first listed genre is not documented as a primary genre;
    retaining all labels preserves other relevant tags.

    Unknown years and years outside the century windows restrict RQ3.
    The century coverage table shows that the vote thresholds retain
    different proportions of older and newer rated movies. The comparison
    therefore concerns a selected population, and its final release year
    is incomplete.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---
    ## Data visualisation

    The figures describe the merged data and the sensitivity of the research
    questions to the voting threshold. All summaries weight each movie equally.
    Genre panels overlap because a movie may have several labels.

    ### Plot 1 — RQ1: runtime groups and audience ratings

    Boxplots compare the four runtime groups at 200 and 500 votes. Boxes show
    the middle 50% of movie ratings; whiskers use the standard 1.5-IQR rule.
    Outlier markers are hidden for readability, but all observations enter the
    summaries. The thresholds define nested samples, not independent groups.
    """)
    return


@app.cell
def _(COMPARISON_MIN_VOTES, MIN_VOTES, df_rq1, pd, plt, runtime_labels):
    if df_rq1.empty:
        raise ValueError("No valid RQ1 movies. Review runtime coverage.")
    _strict_runtime = df_rq1.loc[df_rq1["numVotes"].ge(COMPARISON_MIN_VOTES)]
    _summaries = []
    fig_rq1, _axes = plt.subplots(1, 2, figsize=(12, 5), sharey=True)
    for _ax, _threshold, _data in [
        (_axes[0], MIN_VOTES, df_rq1),
        (_axes[1], COMPARISON_MIN_VOTES, _strict_runtime),
    ]:
        _summary = _data.groupby("runtime_band", observed=False)["averageRating"].agg(
            n="count", median="median", mean="mean",
            q25=lambda _s: _s.quantile(0.25), q75=lambda _s: _s.quantile(0.75),
        ).reset_index()
        _summary["minimum_votes"] = _threshold
        _summary["iqr"] = _summary["q75"] - _summary["q25"]
        _summaries.append(_summary)
        _groups, _positions, _ticks = [], [], []
        for _position, _band in enumerate(runtime_labels, start=1):
            _values = _data.loc[_data["runtime_band"].eq(_band), "averageRating"]
            _ticks.append(f"{_band}\n(n={len(_values):,})")
            if not _values.empty:
                _groups.append(_values.to_numpy())
                _positions.append(_position)
        if _groups:
            _ax.boxplot(_groups, positions=_positions, showfliers=False)
        _ax.set_xticks(range(1, len(runtime_labels) + 1), _ticks, rotation=20)
        _ax.set_xlim(0.5, len(runtime_labels) + 0.5)
        _ax.set_ylim(0.8, 10.2)
        _ax.set_xlabel("Runtime group (minutes)")
        _ax.set_title(f"Votes ≥{_threshold:,}: n={len(_data):,}")
    rq1_threshold_comparison = pd.concat(_summaries, ignore_index=True)
    _axes[0].set_ylabel("IMDb weighted average rating (1–10)")
    fig_rq1.suptitle("Runtime groups and ratings under two vote thresholds")
    fig_rq1.tight_layout()
    print("\nRuntime-group statistics under both vote thresholds")
    print((rq1_threshold_comparison.round(3)).to_string(index=False, max_rows=None, max_cols=None, max_colwidth=None))
    fig_rq1
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Rating medians rise across the four runtime groups under both vote rules.
    This snapshot provides no descriptive support for the proposed longer-film
    rating decline. The longest group has a wider middle spread than the
    preceding group, while its movie count is much smaller.

    The distributions overlap, and unequal group sizes leave room for genre
    and release-era composition to affect the pattern. Viewer fatigue is not
    observed by these data.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Plot 2 — RQ2: ratings and voting participation within genres

    Each panel shows the main sample's rating–log-vote distribution; hexagon
    colour represents the number of movies in that panel's bin on a log scale.
    Lines join conditional median log-votes in the six fixed rating bands for
    the main and stricter samples. They are descriptive summaries, not fitted
    trends. The table gives the counts and vote medians behind each point,
    including sparse high-score groups.
    """)
    return


@app.cell
def _(
    COMPARISON_MIN_VOTES,
    MIN_VOTES,
    RATING_BAND_LABELS,
    SELECTED_GENRES,
    df_genre_memberships,
    df_genre_strict,
    np,
    pd,
    plt,
):
    if df_genre_memberships.empty:
        raise ValueError("No selected-genre movies.")
    _samples = pd.concat([
        df_genre_memberships.assign(minimum_votes=MIN_VOTES),
        df_genre_strict.assign(minimum_votes=COMPARISON_MIN_VOTES),
    ], ignore_index=True)
    rq2_band_summary = _samples.groupby(
        ["minimum_votes", "genre", "rating_band"], observed=False
    ).agg(
        n_movies=("tconst", "nunique"),
        median_votes=("numVotes", "median"),
        median_log10_votes=("log10_votes", "median"),
    ).reset_index()
    _centres = [2.5, 4.5, 5.5, 6.5, 7.5, 9.0]
    _vote_low = np.log10(MIN_VOTES)
    _vote_high = float(df_genre_memberships["log10_votes"].max()) + 0.1
    fig_rq2, _axes = plt.subplots(2, 3, figsize=(15, 9))
    for _ax, _genre in zip(_axes.flat, SELECTED_GENRES):
        _data = df_genre_memberships.loc[
            df_genre_memberships["genre"].eq(_genre)
        ]
        if not _data.empty:
            _hex = _ax.hexbin(
                _data["averageRating"].to_numpy(),
                _data["log10_votes"].to_numpy(),
                gridsize=25, mincnt=1, bins="log", cmap="Blues",
                extent=(1, 10, _vote_low, _vote_high),
            )
            fig_rq2.colorbar(_hex, ax=_ax, label="Films per hexagon")
        for _threshold, _color, _style in [
            (MIN_VOTES, "darkorange", "-"),
            (COMPARISON_MIN_VOTES, "firebrick", "--"),
        ]:
            _summary = rq2_band_summary.loc[
                rq2_band_summary["minimum_votes"].eq(_threshold)
                & rq2_band_summary["genre"].eq(_genre)
            ].set_index("rating_band").reindex(RATING_BAND_LABELS)
            _ax.plot(
                _centres, _summary["median_log10_votes"],
                marker="o", color=_color, linestyle=_style,
                label=f"Median, votes ≥{_threshold}",
            )
        _ax.set_xlim(1, 10)
        _ax.set_ylim(_vote_low - 0.1, _vote_high)
        _ax.set_title(f"{_genre}: n={len(_data):,}")
        _ax.set_xlabel("IMDb weighted average rating (1–10)")
        _ax.set_ylabel("log10(number of IMDb votes)")
    _axes.flat[-1].axis("off")
    _handles, _labels = _axes.flat[0].get_legend_handles_labels()
    _axes.flat[-1].legend(_handles, _labels, loc="upper left", frameon=False)
    _axes.flat[-1].text(
        0.02, 0.60,
        "Rating bands: 1–<4, 4–<5, 5–<6,\n"
        "6–<7, 7–<8, 8–10.\n\n"
        "Points sit at interval midpoints.\n"
        "Check the table for band counts.\n"
        "Genres overlap; panels count memberships.",
        transform=_axes.flat[-1].transAxes, va="top", fontsize=11,
    )
    fig_rq2.suptitle(
        "Rating and voting participation within selected genres\n"
        f"Main sample: {df_genre_memberships['tconst'].nunique():,} unique movies"
    )
    fig_rq2.tight_layout()
    print("\nRating-band participation statistics by genre")
    print((rq2_band_summary.round(3)).to_string(index=False, max_rows=None, max_cols=None, max_colwidth=None))
    fig_rq2
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Median participation generally rises through the middle rating bands,
    but the relationship varies by genre and is not uniformly monotonic.
    In the highest rating band, Animation has much higher median participation
    than Documentary. Horror's median falls relative to the preceding band,
    with a sparse highest-rating group under both vote rules.

    Action and Comedy show a small highest-band decline in the main sample
    that becomes an increase in the stricter sample. This illustrates
    sensitivity to the participation filter. The associations do not show
    that higher ratings cause greater attention, and both samples exclude
    movies below their vote thresholds.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Plot 3 — RQ3: release-century differences within genres

    Paired boxplots compare current ratings for 1901–2000 and 2001–2026 releases
    within each genre in the 200-vote sample. The second panel compares the
    older-minus-newer mean-rating gaps at both vote thresholds; its zero line
    marks no descriptive mean difference. Sample counts and distribution
    summaries for both thresholds are reported in the table.
    """)
    return


@app.cell
def _(
    COMPARISON_MIN_VOTES,
    MIN_VOTES,
    SELECTED_GENRES,
    df_rq3,
    df_rq3_strict,
    era_labels,
    np,
    pd,
    plt,
):
    if df_rq3.empty:
        raise ValueError("No selected-genre movies in the century windows.")
    _samples = pd.concat([
        df_rq3.assign(minimum_votes=MIN_VOTES),
        df_rq3_strict.assign(minimum_votes=COMPARISON_MIN_VOTES),
    ], ignore_index=True)
    rq3_summary = _samples.groupby(
        ["minimum_votes", "genre", "release_era"]
    ).agg(
        n_movies=("tconst", "nunique"),
        rating_mean=("averageRating", "mean"),
        rating_median=("averageRating", "median"),
        rating_q25=("averageRating", lambda _s: _s.quantile(0.25)),
        rating_q75=("averageRating", lambda _s: _s.quantile(0.75)),
    ).reset_index()
    rq3_summary["rating_iqr"] = (
        rq3_summary["rating_q75"] - rq3_summary["rating_q25"]
    )
    rq3_mean_gaps = rq3_summary.pivot(
        index=["minimum_votes", "genre"],
        columns="release_era", values="rating_mean",
    ).reindex(columns=era_labels)
    rq3_mean_gaps["older_minus_newer"] = (
        rq3_mean_gaps[era_labels[0]] - rq3_mean_gaps[era_labels[1]]
    )
    rq3_mean_gaps = rq3_mean_gaps.reset_index()
    fig_rq3, _axes = plt.subplots(
        1, 2, figsize=(14, 6), gridspec_kw={"width_ratios": [1.8, 1]}
    )
    _ticks = []
    for _i, _genre in enumerate(SELECTED_GENRES):
        _counts = []
        for _offset, _era, _color in [
            (-0.18, era_labels[0], "steelblue"),
            (0.18, era_labels[1], "darkorange"),
        ]:
            _values = df_rq3.loc[
                df_rq3["genre"].eq(_genre) & df_rq3["release_era"].eq(_era),
                "averageRating",
            ]
            _counts.append(len(_values))
            if not _values.empty:
                _boxes = _axes[0].boxplot(
                    [_values.to_numpy()], positions=[_i + _offset],
                    widths=0.30, showfliers=False, patch_artist=True,
                )
                _boxes["boxes"][0].set_facecolor(_color)
                _boxes["boxes"][0].set_alpha(0.65)
                _boxes["medians"][0].set_color("black")
        _ticks.append(f"{_genre}\nold n={_counts[0]:,}\nnew n={_counts[1]:,}")
    for _era, _color in zip(era_labels, ["steelblue", "darkorange"]):
        _axes[0].plot([], [], color=_color, linewidth=8, alpha=0.65, label=_era)
    _axes[0].set_xticks(range(len(SELECTED_GENRES)), _ticks, rotation=15)
    _axes[0].set_xlim(-0.6, len(SELECTED_GENRES) - 0.4)
    _axes[0].set_ylim(0.8, 10.2)
    _axes[0].set_xlabel("Genre membership (groups overlap)")
    _axes[0].set_ylabel("IMDb weighted average rating (1–10)")
    _axes[0].set_title(f"Current rating distributions, votes ≥{MIN_VOTES}")
    _axes[0].legend()
    for _threshold, _offset, _color in [
        (MIN_VOTES, -0.08, "steelblue"),
        (COMPARISON_MIN_VOTES, 0.08, "darkorange"),
    ]:
        _gaps = rq3_mean_gaps.loc[
            rq3_mean_gaps["minimum_votes"].eq(_threshold)
        ].set_index("genre").reindex(SELECTED_GENRES)
        _axes[1].scatter(
            _gaps["older_minus_newer"],
            np.arange(len(SELECTED_GENRES)) + _offset,
            color=_color, label=f"Votes ≥{_threshold}", s=55,
        )
    _axes[1].axvline(0, color="gray", linestyle="--")
    _axes[1].set_yticks(range(len(SELECTED_GENRES)), SELECTED_GENRES)
    _axes[1].invert_yaxis()
    _axes[1].set_xlabel("Older minus newer mean rating (points)")
    _axes[1].set_ylabel("Genre membership")
    _axes[1].set_title("Century gaps under both vote thresholds")
    _axes[1].legend()
    fig_rq3.suptitle(
        f"Current ratings of {era_labels[0]} and {era_labels[1]} releases\n"
        f"Main sample: {df_rq3['tconst'].nunique():,} movies; 2026 incomplete"
    )
    fig_rq3.tight_layout()
    print("\nCentury rating statistics by genre")
    print((rq3_summary.round(3)).to_string(index=False, max_rows=None, max_cols=None, max_colwidth=None))
    print("\nOlder-minus-newer mean rating gaps by genre")
    print((rq3_mean_gaps.round(3)).to_string(index=False, max_rows=None, max_cols=None, max_colwidth=None))
    fig_rq3
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Older releases have higher mean ratings in all five genres under both
    vote rules, but the size of the gap varies. Horror shows the largest gap
    in the main sample; Documentary shows little mean separation and equal
    century medians. The stricter sample retains these mean-gap directions.

    These are current evaluations of selected releases. The patterns cannot
    distinguish nostalgia from survival, attention, or other compositional
    differences, nor reconstruct ratings from each movie's original century.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Plot 4 — Sensitivity to the voting threshold

    Density histograms compare the overall rating distributions of the nested
    200-vote and 500-vote samples, using identical bins. This supports the
    eligibility decision shared by all three research questions.
    """)
    return


@app.cell
def _(
    COMPARISON_MIN_VOTES,
    MIN_VOTES,
    df_movies,
    df_vote_strict,
    np,
    plt,
    vote_comparison,
):
    if df_movies.empty:
        raise ValueError("No rated movies available for threshold comparison.")
    fig_threshold, _ax = plt.subplots(figsize=(9, 5))
    _ax.hist(df_movies["averageRating"], bins=np.linspace(1, 10, 37), density=True, histtype="step", linewidth=2, color="steelblue", label=f"Main: votes ≥{MIN_VOTES:,} (n={len(df_movies):,})")
    if not df_vote_strict.empty:
        _ax.hist(df_vote_strict["averageRating"], bins=np.linspace(1, 10, 37), density=True, histtype="step", linewidth=2, color="darkorange", label=f"Stricter: votes ≥{COMPARISON_MIN_VOTES:,} (n={len(df_vote_strict):,})")
    _ax.set_xlabel("IMDb weighted movie-average rating (1–10)")
    _ax.set_ylabel("Density across matched movies")
    _ax.set_title("Rating distributions under two voting thresholds")
    _ax.legend()
    fig_threshold.tight_layout()
    print("\nVote-threshold rating statistics")
    print((vote_comparison.iloc[:2].round(4)).to_string(index=False, max_rows=None, max_cols=None, max_colwidth=None))
    fig_threshold
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    The rating distributions overlap substantially. The stricter sample
    has a higher median and slightly smaller across-film standard deviation,
    alongside a substantial reduction in coverage. The table accompanying
    the plot reports those statistics directly.

    This descriptive shift does not establish normality or validate either
    threshold as an optimal reliability rule.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---
    ## AI statement

    Our group used AI to help optimize the code for reading the original
    datasets. We also provided AI with our dataset information and asked it
    to organize that information into tables in Markdown cells. For this
    step, AI assisted with formatting and organization; the underlying
    information and conclusions were summarized by our group.

    We also consulted AI for explanations of how to use some pandas (`pd`)
    functions.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---
    ## Decision log

    These entries record three consequential eligibility and cleaning choices.
    Each alternative is executed on the same snapshot above, so the evidence
    shows the change in coverage or summaries produced by the alternative.
    """)
    return


@app.cell
def _(vote_comparison, vote_rule_effect):
    print("\n1. Vote-threshold statistics")
    print((vote_comparison.iloc[:2].round(4)).to_string(index=False, max_rows=None, max_cols=None, max_colwidth=None))
    print("\n2. Vote-rule coverage effect")
    print((vote_rule_effect.round(3)).to_string(index=False, max_rows=None, max_cols=None, max_colwidth=None))
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Entry 1 — Minimum number of votes

    **Decision.** Use **MIN_VOTES** for the master sample to exclude very
    low-participation titles while preserving broader coverage. This is an
    operational inclusion criterion, rather than calibrated rating precision.

    **Alternative.** Require the stricter **COMPARISON_MIN_VOTES** threshold.

    **Evidence.** The vote-threshold statistics and coverage-effect tables
    above report sample sizes, retained fractions, and rating summaries.
    The question-level comparisons show rising runtime medians and positive
    older-minus-newer mean gaps under both rules. Action and Comedy's
    highest-rating participation pattern changes direction.

    **Consequence.** Running the stricter alternative removes a substantial
    share of eligible movies and raises the median rating. We retain the main
    sample for coverage and show the stricter comparisons alongside it.
    Results remain conditional on participation; neither rule eliminates
    selection bias or guarantees a normal rating distribution.
    """)
    return


@app.cell
def _(genre_alternative_comparison, genre_policy_coverage):
    print("\n1. Genre-policy coverage")
    print((genre_policy_coverage).to_string(index=False, max_rows=None, max_cols=None, max_colwidth=None))
    print("\n2. Per-genre alternative comparison")
    print((genre_alternative_comparison.round(2)).to_string(index=False, max_rows=None, max_cols=None, max_colwidth=None))
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Entry 2 — Retain all selected genre labels

    **Decision.** Expand the genre list and keep one record per **(tconst, genre)**
    in the membership view, while preserving one movie per row in the master.
    This retains mixed-genre films' relevant labels for RQ2 and RQ3.

    **Alternative.** Keep only the first listed IMDb genre, then retain movies
    whose first label is selected. This creates disjoint groups but assigns
    primary status to list position, which the source does not establish.

    **Evidence.** The genre-policy coverage table above reports unique movies,
    memberships, and the movies lost under the executed alternative. The
    per-genre table compares group sizes and rating and participation medians.
    First-label selection substantially reduces several genre groups.

    **Consequence.** The first-label alternative discards otherwise eligible
    movies from the genre questions and changes group composition. We keep
    all selected tags and report both film and membership counts. Groups
    overlap, so later inferential work must account for repeated films.
    """)
    return


@app.cell
def _(global_filter_coverage, global_losses):
    print("\n1. Global-filter coverage")
    print((global_filter_coverage).to_string(index=False, max_rows=None, max_cols=None, max_colwidth=None))
    print("\n2. Question-specific versus global filtering")
    print((global_losses).to_string(index=False, max_rows=None, max_cols=None, max_colwidth=None))
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Entry 3 — Question-specific attribute availability

    **Decision.** Keep vote-eligible matched movies in the master when an
    attribute is missing. RQ1 requires an eligible runtime; RQ2 requires a
    selected genre; RQ3 additionally requires a year in its century windows.
    The duration range defines study scope without declaring outside records
    erroneous.

    **Alternative.** Before any question, require an in-range runtime,
    a recorded genre, and a release year in the century windows.

    **Evidence.** The global-filter coverage table above reports retained and
    removed master movies. The question-by-question comparison shows the
    additional losses under the executed global complete-case alternative.

    **Consequence.** A global filter removes films from RQ2 for absent or
    out-of-scope runtime or year, and from RQ3 for runtime. Those comparisons
    do not require these attributes. We preserve question-relevant records
    and make every denominator explicit, while recognising that missingness
    can still be systematic.
    """)
    return


if __name__ == "__main__":
    app.run()
