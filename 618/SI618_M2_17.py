# /// script
# requires-python = ">=3.12,<3.14"
# dependencies = [
#     "marimo==0.25.1",
#     "pandas>=2.2,<4",
#     "numpy>=1.26,<3",
#     "matplotlib>=3.9,<4",
#     "scipy>=1.13,<2",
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

    **SI 618 — Project Milestone 2: analysis**

    **Group:** 17

    | Member | Name | Uniqname |
    |---|---|---|
    | 1 | Haoyuan Jin | jhaoyuan |
    | 2 | Haoran Shen | michesta |

    We continue the three questions from Milestone 1 using the same local IMDb
    snapshot, downloaded on October 11, 2026. Each film receives equal weight;
    its published IMDb score is already a weighted audience average.
    """)
    return


@app.cell
def _():
    import marimo as mo

    return (mo,)


@app.cell
def _():
    import csv
    import itertools
    import json
    from pathlib import Path

    import matplotlib.pyplot as plt
    import numpy as np
    import pandas as pd
    from scipy import stats

    pd.set_option("display.max_columns", 30)
    pd.set_option("display.width", 160)
    plt.style.use("seaborn-v0_8-whitegrid")
    return Path, csv, itertools, json, np, pd, plt, stats


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---
    ## Response to feedback

    This record follows the Canvas feedback from **Chris Teplovs** and our
    notes for the **November 11 Project Studio meeting**. The explanations
    below elaborate the four points in those notes; they are not a transcript.

    **1. Survivorship and RQ3.** We agreed that older films with enough IMDb
    votes are a selected group: less remembered films can be absent from IMDb,
    have no published rating, or fail our vote cutoff. We therefore keep RQ3
    explicitly about *current ratings of eligible IMDb releases*, and add a
    left-join audit of voting-status proportions by decade and genre, including
    movies without published ratings, in Question 3.

    **Change in our interpretation.** Similar century gaps at 200 and 500 votes
    do not remove survivorship bias. The audit examines observable selection
    among IMDb-listed movies; it cannot recover missing films or unknown scores,
    and cannot establish that twentieth-century films were generally better.

    **2. Statistical significance and effect size.** We explained that the
    large sample can make a small difference statistically detectable, so we
    now report rating-point differences, Cohen's d, confidence intervals and
    distribution plots for mean comparisons, and correlation sizes for RQ2.
    We judge practical size from the actual score change, its size relative to
    within-group variation and stability at both cutoffs; we do not label an
    effect important simply because its p-value is small.

    **3. Meeting decision A — `assign`, `str.split`, and `explode`.** We explained
    that `str.split(",")` turns, for example, `Action,Comedy` into a list;
    `assign(genre=...)` creates a new list-valued column while preserving the
    film's ID, rating, year and other attributes. `explode("genre")` then makes
    one row per label, copying those attributes, so the same film can contribute
    to both the Action and Comedy analyses in RQ2 and RQ3. Keeping only the first
    label would discard relevant memberships and assume that IMDb's list order
    identifies a primary genre, which our data do not establish.

    **Decision retained; analysis changed.** We still retain all selected labels,
    strip whitespace and deduplicate `(tconst, genre)`, with one row per film in
    the master table. The discussion makes the inference consequence explicit:
    genre memberships are not independent films, so each test uses unique films
    within one genre; between-genre comparisons of effects remain descriptive.

    **4. Meeting decision B — the two vote cutoffs.** We explained that
    `numVotes.ge(MIN_VOTES)` keeps scores based on at least **200 votes** and
    `numVotes.ge(COMPARISON_MIN_VOTES)` separately keeps at least **500 votes**
    from the same valid rated pool. These cutoffs reduce the influence of
    very low-participation titles, while the first retains broader coverage
    and the second shows how the answer changes under stricter eligibility.

    **Decision retained; interpretation refined.** A title with 200–499 votes
    contributes to the main analysis only, and a title with at least 500 votes
    contributes to both: the samples are nested, not independent replications.
    More votes do not guarantee an unbiased or precise score, and across-film
    spread is not the uncertainty of a film's rating. We keep both rules,
    report the coverage loss and repeat every question-level comparison;
    neither rule recovers individual-voter variation or corrects selection.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---
    ## Research questions

    The wording and populations below are unchanged from M1. We have refined
    the interpretation of RQ3 in response to feedback, rather than changing its
    wording to favor a particular result.

    | Question | Wording | Columns and derived variables |
    |---|---|---|
    | RQ1 | How do IMDb rating distributions differ among movies lasting 30–<90, 90–<120, 120–<150, and 150–360 minutes? | `runtimeMinutes` from basics; `averageRating`, `numVotes` from ratings; derived `runtime_band`. |
    | RQ2 | How does the relationship between audience rating and IMDb voting participation vary across Comedy, Horror, Action, Animation, and Documentary movies? | `genres` from basics; `averageRating`, `numVotes` from ratings; derived `genre`, `log10_votes`, `rating_band`. |
    | RQ3 | How do current IMDb rating distributions differ between twentieth-century releases (1901–2000) and twenty-first-century releases (2001–2026), and how do those differences vary across the five selected genres? | `startYear`, `genres` from basics; `averageRating`, `numVotes` from ratings; derived `release_era`, `genre`. |

    ### Data preparation shared by the three questions

    We repeat M1's loading, numeric cleaning, identifier checks and one-to-one
    merge here; no execution of M1 or previously saved merged file is required.
    The sources are IMDb's [title.basics](https://datasets.imdbws.com/title.basics.tsv.gz)
    and [title.ratings](https://datasets.imdbws.com/title.ratings.tsv.gz), described
    in the [non-commercial dataset documentation](https://data.imdb.com/non-commercial-datasets/).
    Information courtesy of IMDb (https://www.imdb.com). Used with permission.

    We reuse the local compressed files and display their recorded download
    metadata. A missing local file stops execution instead of silently replacing
    this snapshot with today's data. Put the two files in `data/` beside this
    notebook (or directly beside it).

    `titleType == "movie"` defines the source population. Numeric conversion
    failures and invalid values become missing, as in M1; malformed IDs and all
    copies of duplicated IDs are excluded. A **left join** retains movies without
    ratings for the selection audit; valid matched ratings produce exactly the
    same eligible samples as M1's inner join. Missing runtime, genre or year
    excludes a movie only from questions requiring that attribute.

    **Inference scope.** These are observational, selected title records, not
    a random sample of all films or voters. Unique IDs remove repeated titles
    within a test, but franchises, shared creators and audiences can still make
    films dependent. That dependence could make p-values too small and intervals
    too narrow; these files do not identify the relevant clusters, so all
    inferential results are conditional approximations, not population guarantees.
    In printed tables, a p-value displayed as `0` means numerical underflow,
    not an exactly zero probability; narrative cells flag that explicitly.
    """)
    return


@app.cell
def _():
    MIN_VOTES = 200
    COMPARISON_MIN_VOTES = 500
    THRESHOLDS = [MIN_VOTES, COMPARISON_MIN_VOTES]
    SELECTED_GENRES = ["Comedy", "Horror", "Action", "Animation", "Documentary"]
    RUNTIME_LABELS = ["30–<90 min", "90–<120 min", "120–<150 min", "150–360 min"]
    ERA_LABELS = ["1901–2000", "2001–2026"]
    RATING_BINS = [1, 4, 5, 6, 7, 8, 10.1]
    RATING_LABELS = ["1–<4", "4–<5", "5–<6", "6–<7", "7–<8", "8–10"]
    ALPHA = 0.05
    return (
        ALPHA, COMPARISON_MIN_VOTES, ERA_LABELS, MIN_VOTES, RATING_BINS,
        RATING_LABELS, RUNTIME_LABELS, SELECTED_GENRES, THRESHOLDS,
    )


@app.cell
def _(Path, csv, json, mo, np, pd):
    _base = Path(mo.notebook_dir())
    _sources = []
    _paths = {}
    for _filename in ["title.basics.tsv.gz", "title.ratings.tsv.gz"]:
        _candidates = [_base / "data" / _filename, _base / _filename]
        _path = next((_p for _p in _candidates if _p.is_file()), None)
        if _path is None:
            raise FileNotFoundError(f"Missing M1 snapshot: {_filename}; place it in {_base / 'data'}.")
        _paths[_filename] = _path
        _metadata_path = Path(str(_path) + ".download.json")
        _metadata = json.loads(_metadata_path.read_text(encoding="utf-8")) if _metadata_path.is_file() else {}
        _sources.append({
            "file": _filename, "source": str(_path),
            "recorded_download": _metadata.get("downloaded_at", "Not recorded"),
            "recorded_sha256": _metadata.get("sha256", "Not recorded"),
        })
    snapshot_sources = pd.DataFrame(_sources)
    _read_options = dict(
        sep="\t", compression="gzip", encoding="utf-8", dtype="string",
        na_values=[r"\N", ""], keep_default_na=False,
        quoting=csv.QUOTE_NONE, chunksize=200_000,
    )
    _parts = []
    _basics_rows = 0
    for _chunk in pd.read_csv(
        _paths["title.basics.tsv.gz"],
        usecols=["tconst", "titleType", "primaryTitle", "startYear", "runtimeMinutes", "genres"],
        **_read_options,
    ):
        _basics_rows += len(_chunk)
        _parts.append(_chunk.loc[_chunk["titleType"].eq("movie")].copy())
    _basics = pd.concat(_parts, ignore_index=True)
    _raw_movies = len(_basics)
    _movie_ids = set(_basics["tconst"].dropna())
    _parts = []
    _ratings_rows = 0
    for _chunk in pd.read_csv(_paths["title.ratings.tsv.gz"], **_read_options):
        _ratings_rows += len(_chunk)
        _parts.append(_chunk.loc[_chunk["tconst"].isin(_movie_ids)].copy())
    _ratings = pd.concat(_parts, ignore_index=True)
    _raw_ratings = len(_ratings)
    _numeric_records = []
    for _frame, _name, _columns in [
        (_basics, "basics movies", ["startYear", "runtimeMinutes"]),
        (_ratings, "movie ratings", ["averageRating", "numVotes"]),
    ]:
        for _column in _columns:
            _original = _frame[_column]
            _values = pd.to_numeric(_original, errors="coerce").astype("float64")
            if _column == "startYear":
                _invalid = _values.notna() & (~_values.between(1800, 2100) | _values.ne(_values.round()))
            elif _column == "runtimeMinutes":
                _invalid = _values.notna() & ((_values <= 0) | ~np.isfinite(_values))
            elif _column == "averageRating":
                _invalid = _values.notna() & ~_values.between(1, 10)
            else:
                _invalid = _values.notna() & ((_values < 1) | ~np.isfinite(_values) | _values.ne(_values.round()))
            _numeric_records.append({
                "source": _name, "column": _column,
                "source_missing": int(_original.isna().sum()),
                "conversion_failures": int((_original.notna() & _values.isna()).sum()),
                "invalid_to_missing": int(_invalid.sum()),
            })
            _frame[_column] = _values.mask(_invalid)
    numeric_audit = pd.DataFrame(_numeric_records)
    _basics_keyed = _basics.loc[_basics["tconst"].str.fullmatch(r"tt\d+", na=False)]
    _ratings_keyed = _ratings.loc[_ratings["tconst"].str.fullmatch(r"tt\d+", na=False)]
    _basics_clean = _basics_keyed.loc[~_basics_keyed.duplicated("tconst", keep=False)].copy()
    _ratings_clean = _ratings_keyed.loc[~_ratings_keyed.duplicated("tconst", keep=False)].copy()
    movie_universe = _basics_clean.merge(
        _ratings_clean, on="tconst", how="left", validate="one_to_one", indicator=True,
    )
    _valid = movie_universe["averageRating"].notna() & movie_universe["numVotes"].notna()
    movie_universe["valid_rating"] = _valid
    preparation_audit = pd.DataFrame([
        {"step": "Full basics source", "movies_or_records": _basics_rows},
        {"step": "Select titleType == movie", "movies_or_records": _raw_movies},
        {"step": "Basics: valid identifiers", "movies_or_records": len(_basics_keyed)},
        {"step": "Basics: unique identifiers", "movies_or_records": len(_basics_clean)},
        {"step": "Full ratings source", "movies_or_records": _ratings_rows},
        {"step": "Ratings restricted to source movie IDs", "movies_or_records": _raw_ratings},
        {"step": "Ratings: valid identifiers", "movies_or_records": len(_ratings_keyed)},
        {"step": "Ratings: unique identifiers", "movies_or_records": len(_ratings_clean)},
        {"step": "Left-joined movie universe", "movies_or_records": len(movie_universe)},
        {"step": "Matched rating records", "movies_or_records": int(movie_universe["_merge"].eq("both").sum())},
        {"step": "No matching rating record", "movies_or_records": int(movie_universe["_merge"].eq("left_only").sum())},
        {"step": "Matched records with invalid/missing rating or votes", "movies_or_records": int((movie_universe["_merge"].eq("both") & ~_valid).sum())},
        {"step": "Valid matched rated movies", "movies_or_records": int(_valid.sum())},
    ])
    assert movie_universe["tconst"].is_unique
    print("Local snapshot provenance (recorded hashes, not re-downloaded files)")
    print(snapshot_sources.to_string(index=False))
    print("\nLoading, cleaning and merge audit")
    print(preparation_audit.to_string(index=False))
    print("\nNumeric cleaning checks")
    print(numeric_audit.to_string(index=False))
    return movie_universe, numeric_audit, preparation_audit, snapshot_sources


@app.cell
def _(ERA_LABELS, RATING_BINS, RATING_LABELS, RUNTIME_LABELS, SELECTED_GENRES, THRESHOLDS, movie_universe, np, pd):
    def prepare_movies(frame):
        _movies = frame.copy()
        _movies["log10_votes"] = np.log10(_movies["numVotes"].astype(float))
        _runtime = _movies["runtimeMinutes"].where(_movies["runtimeMinutes"].between(30, 360))
        _movies["runtime_band"] = pd.cut(
            _runtime, bins=[30, 90, 120, 150, np.inf], labels=RUNTIME_LABELS, right=False,
        )
        _movies["rating_band"] = pd.cut(
            _movies["averageRating"], bins=RATING_BINS, labels=RATING_LABELS, right=False,
        )
        _movies["release_era"] = pd.Series(pd.NA, index=_movies.index, dtype="string")
        for _era, _lo, _hi in [(ERA_LABELS[0], 1901, 2000), (ERA_LABELS[1], 2001, 2026)]:
            _movies.loc[_movies["startYear"].between(_lo, _hi), "release_era"] = _era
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

    samples = {}
    genre_samples = {}
    _coverage = []
    for _threshold in THRESHOLDS:
        _eligible = movie_universe.loc[
            movie_universe["valid_rating"] & movie_universe["numVotes"].ge(_threshold)
        ]
        samples[_threshold] = prepare_movies(_eligible)
        genre_samples[_threshold] = expand_selected_genres(samples[_threshold])
        _genre = genre_samples[_threshold]
        _era = _genre.dropna(subset=["release_era"])
        assert samples[_threshold]["tconst"].is_unique
        assert not _genre.duplicated(["tconst", "genre"]).any()
        _coverage.append({
            "minimum_votes": _threshold, "master_movies": len(_eligible),
            "RQ1_movies": int(samples[_threshold]["runtime_band"].notna().sum()),
            "RQ2_unique_movies": _genre["tconst"].nunique(), "RQ2_memberships": len(_genre),
            "RQ3_unique_movies": _era["tconst"].nunique(), "RQ3_memberships": len(_era),
            "rating_mean": _eligible["averageRating"].mean(),
            "rating_median": _eligible["averageRating"].median(),
        })
    sample_coverage = pd.DataFrame(_coverage)
    assert set(samples[THRESHOLDS[1]]["tconst"]).issubset(set(samples[THRESHOLDS[0]]["tconst"]))
    print("Question-specific denominators: movies and genre memberships are distinct")
    print(sample_coverage.round(4).to_string(index=False))
    return expand_selected_genres, genre_samples, prepare_movies, sample_coverage, samples


@app.cell
def _(ALPHA, np, stats):
    def p_text(value):
        if not np.isfinite(value):
            return "not estimated"
        if value == 0:
            return "< 1e-300 (numerical underflow)"
        return f"{value:.3g}"

    def welch_comparison(first, second, family_size):
        # All differences below use first minus second. SDs describe films, not voters.
        _a, _b = np.asarray(first, dtype=float), np.asarray(second, dtype=float)
        _n1, _n2 = len(_a), len(_b)
        if min(_n1, _n2) < 2:
            raise ValueError("Each comparison needs at least two films per group.")
        _v1, _v2 = _a.var(ddof=1), _b.var(ddof=1)
        _se2 = _v1 / _n1 + _v2 / _n2
        if _se2 <= 0:
            raise ValueError("A mean comparison needs nonzero variance.")
        _df = _se2**2 / ((_v1 / _n1)**2 / (_n1 - 1) + (_v2 / _n2)**2 / (_n2 - 1))
        _difference = _a.mean() - _b.mean()
        _se = np.sqrt(_se2)
        _test = stats.ttest_ind(_a, _b, equal_var=False)
        _pooled_sd = np.sqrt(((_n1 - 1) * _v1 + (_n2 - 1) * _v2) / (_n1 + _n2 - 2))
        _critical = stats.t.ppf(1 - ALPHA / 2, _df)
        _family_critical = stats.t.ppf(1 - ALPHA / (2 * family_size), _df)
        return {
            "n_first": _n1, "n_second": _n2,
            "mean_first": _a.mean(), "mean_second": _b.mean(),
            "difference": _difference, "cohens_d": _difference / _pooled_sd,
            "t": float(_test.statistic), "df": _df, "p_raw": float(_test.pvalue),
            "p_bonferroni": min(1.0, float(_test.pvalue) * family_size),
            "ci95_low": _difference - _critical * _se,
            "ci95_high": _difference + _critical * _se,
            "family_ci_low": _difference - _family_critical * _se,
            "family_ci_high": _difference + _family_critical * _se,
        }

    return p_text, welch_comparison


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---
    ## Question 1 — How do IMDb rating distributions differ among runtime groups?

    ### Approach

    We compare the original four non-overlapping duration bands using counts,
    means, medians, interquartile ranges and boxplots (04b). To locate mean
    differences, we use all **six two-sided Welch t-tests** (05a), which allow
    unequal group variances and sizes. We do not need an equal-variance ANOVA
    as a prerequisite for these planned, corrected comparisons.

    The observations in each test are distinct films in disjoint runtime groups.
    We verify uniqueness and report group sizes, SDs, skewness, Q–Q plots and
    a median-centered Levene check. Ratings are bounded and not exactly normal;
    large group sizes support the approximation for group means, rather than
    making individual scores normal. Welch addresses unequal variances, but
    cannot fix unobserved dependence or selection into this sample.

    **Multiplicity and magnitude.** The family includes six comparisons at
    each of two cutoffs: **12 tests** with Bonferroni-adjusted p-values (06b).
    We show ordinary 95% intervals and simultaneous family-95% intervals
    (each uses confidence level 1 − .05/12), raw score differences and Cohen's d
    using the pooled SD as a descriptive scale. This standardization does not
    assume equal variances for the Welch test. We also report descriptive
    eta-squared, the fraction of sample score variation between runtime groups.

    For the decision log, we execute ordinary one-way ANOVA as an alternative,
    while interpreting mean comparisons with Welch when spreads differ.

    ### Result
    """)
    return


@app.cell
def _(RUNTIME_LABELS, THRESHOLDS, itertools, np, pd, samples, stats, welch_comparison):
    _descriptions, _tests, _checks = [], [], []
    for _threshold in THRESHOLDS:
        _frame = samples[_threshold].dropna(subset=["runtime_band"])
        assert _frame["tconst"].is_unique
        _groups = []
        for _band in RUNTIME_LABELS:
            _values = _frame.loc[_frame["runtime_band"].eq(_band), "averageRating"].to_numpy(float)
            _groups.append(_values)
            _descriptions.append({
                "minimum_votes": _threshold, "runtime_band": _band, "n": len(_values),
                "mean": _values.mean(), "median": np.median(_values), "sd": _values.std(ddof=1),
                "q25": np.quantile(_values, .25), "q75": np.quantile(_values, .75),
                "skewness": stats.skew(_values, bias=False),
            })
        _levene = stats.levene(*_groups, center="median")
        _anova = stats.f_oneway(*_groups)
        _grand_mean = _frame["averageRating"].mean()
        _between = sum(len(_g) * (_g.mean() - _grand_mean)**2 for _g in _groups)
        _total = sum(((_g - _grand_mean)**2).sum() for _g in _groups)
        _checks.append({
            "minimum_votes": _threshold, "n_unique_films": len(_frame),
            "duplicate_ids": int(_frame["tconst"].duplicated().sum()),
            "largest_to_smallest_variance": max(_g.var(ddof=1) for _g in _groups) / min(_g.var(ddof=1) for _g in _groups),
            "levene_W": _levene.statistic, "levene_p": _levene.pvalue,
            "eta_squared_descriptive": _between / _total,
            "alternative_ANOVA_F": _anova.statistic,
            "alternative_ANOVA_df_between": 3, "alternative_ANOVA_df_within": len(_frame) - 4,
            "alternative_ANOVA_p": _anova.pvalue,
        })
        for _i, _j in itertools.combinations(range(4), 2):
            # Later/longer band minus earlier/shorter band.
            _tests.append({
                "minimum_votes": _threshold, "first_band": RUNTIME_LABELS[_j],
                "second_band": RUNTIME_LABELS[_i],
                **welch_comparison(_groups[_j], _groups[_i], family_size=12),
            })
    rq1_descriptives = pd.DataFrame(_descriptions)
    rq1_tests = pd.DataFrame(_tests)
    rq1_checks = pd.DataFrame(_checks)
    print("Runtime distributions")
    print(rq1_descriptives.round(4).to_string(index=False))
    print("\nAssumption checks and executed equal-variance ANOVA alternative")
    print(rq1_checks.to_string(index=False, float_format=lambda _x: f"{_x:.6g}"))
    print("\nWelch tests: longer band minus shorter band; family contains 12 tests")
    print(rq1_tests.to_string(index=False, float_format=lambda _x: f"{_x:.6g}"))
    return rq1_checks, rq1_descriptives, rq1_tests


@app.cell
def _(MIN_VOTES, RUNTIME_LABELS, THRESHOLDS, np, plt, rq1_descriptives, samples, stats):
    fig_rq1, _axes = plt.subplots(1, 2, figsize=(13, 5))
    _main = samples[MIN_VOTES].dropna(subset=["runtime_band"])
    _groups = [_main.loc[_main["runtime_band"].eq(_b), "averageRating"].to_numpy(float) for _b in RUNTIME_LABELS]
    _boxes = _axes[0].boxplot(_groups, showfliers=False, patch_artist=True)
    for _box in _boxes["boxes"]:
        _box.set_facecolor("lightsteelblue")
    _axes[0].set_xticks(range(1, 5), [f"{_b}\nn={len(_v):,}" for _b, _v in zip(RUNTIME_LABELS, _groups)])
    _axes[0].set(xlabel="Runtime (minutes)", ylabel="IMDb weighted average rating (1–10)",
                 title=f"Rating distributions, votes ≥{MIN_VOTES}", ylim=(.8, 10.2))
    for _threshold, _color in zip(THRESHOLDS, ["steelblue", "darkorange"]):
        _table = rq1_descriptives.loc[rq1_descriptives["minimum_votes"].eq(_threshold)].set_index("runtime_band").reindex(RUNTIME_LABELS)
        _axes[1].plot(np.arange(4), _table["mean"], "o-", color=_color, label=f"Votes ≥{_threshold}")
    _axes[1].set_xticks(range(4), RUNTIME_LABELS, rotation=15)
    _axes[1].set(xlabel="Runtime (minutes)", ylabel="Mean IMDb rating (points)", title="Mean pattern under both vote rules")
    _axes[1].legend()
    fig_rq1.tight_layout()
    fig_rq1
    return


@app.cell
def _(MIN_VOTES, RUNTIME_LABELS, plt, samples, stats):
    fig_rq1_qq, _axes = plt.subplots(2, 2, figsize=(10, 8))
    for _ax, _band in zip(_axes.flat, RUNTIME_LABELS):
        _values = samples[MIN_VOTES].loc[samples[MIN_VOTES]["runtime_band"].eq(_band), "averageRating"].to_numpy(float)
        stats.probplot(_values, dist="norm", plot=_ax)
        _ax.set_title(f"{_band}: n={len(_values):,}")
        _ax.set_xlabel("Theoretical normal quantile")
        _ax.set_ylabel("Observed film rating")
    fig_rq1_qq.suptitle("Normal Q–Q diagnostics: individual ratings, main sample")
    fig_rq1_qq.tight_layout()
    fig_rq1_qq
    return


@app.cell(hide_code=True)
def _(MIN_VOTES, THRESHOLDS, mo, p_text, rq1_checks, rq1_descriptives, rq1_tests):
    _main = rq1_descriptives.loc[rq1_descriptives["minimum_votes"].eq(MIN_VOTES)]
    _contrast = rq1_tests.loc[
        rq1_tests["minimum_votes"].eq(MIN_VOTES)
        & rq1_tests["first_band"].eq("150–360 min")
        & rq1_tests["second_band"].eq("30–<90 min")
    ].iloc[0]
    _strict = rq1_tests.loc[
        rq1_tests["minimum_votes"].eq(THRESHOLDS[1])
        & rq1_tests["first_band"].eq("150–360 min")
        & rq1_tests["second_band"].eq("30–<90 min")
    ].iloc[0]
    _check = rq1_checks.iloc[0]
    mo.md(f"""
    The smallest main-sample group has **{int(_main['n'].min()):,} films**;
    the largest/smallest variance ratio is **{_check['largest_to_smallest_variance']:.2f}**
    (Levene W={_check['levene_W']:.2f}, p={p_text(_check['levene_p'])}).
    The Q–Q plots show bounded, discretized distributions with departures from
    normality, so we use the large-group mean approximation and unequal-variance
    tests; we do not claim that the raw scores became normal.
    Boxplots hide individual points beyond the whiskers for readability; all
    observations remain in the numerical analysis.

    ### Answer

    In the {int(_check['n_unique_films']):,}-film main comparison, mean ratings
    increase across the four runtime bands: the longest band exceeds the
    shortest by **{_contrast['difference']:.2f} points** (95% CI
    {_contrast['ci95_low']:.2f} to {_contrast['ci95_high']:.2f};
    d={_contrast['cohens_d']:.2f}, adjusted p={p_text(_contrast['p_bonferroni'])}),
    and the corresponding difference is {_strict['difference']:.2f} at 500 votes.
    Runtime groups describe {_check['eta_squared_descriptive']:.1%} of sample
    rating variation, so the mean pattern coexists with substantial overlap
    between films and does not support our original motivation of a decline
    for longer films.
    This association cannot show viewer fatigue or an effect of adding minutes:
    genre, release era, production resources and selection can differ across bands.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---
    ## Question 2 — How does the rating–voting relationship vary across genres?

    ### Approach

    Voting participation is strongly right-skewed, so the plots use
    **log10(numVotes)**: a one-unit increase represents ten times as many votes.
    We inspect hexbin plots and fixed-rating-band medians, with band counts,
    rather than assuming a straight line describes every part of the range.

    Our primary statistic is **Spearman's rank correlation** (05b): it summarizes
    a monotonic association without requiring a straight line, normally
    distributed variables or constant residual variance. The diagnostic table
    compares Pearson's r for raw votes and log votes with Spearman's rho, and
    reports skewness and repeated score values. A log transform preserves ranks,
    so it changes Pearson's r and display spacing but not Spearman's rho.

    Each genre-specific test uses one record per `tconst`; overlapping genres
    never form one pooled test. Spearman's two-sided null is zero rank
    association. We use SciPy's large-sample p-value approximation (all groups
    have well over 500 movies), with ranks accounting for tied values, and
    Bonferroni adjustment across **five genres × two cutoffs = 10 tests**.
    Independence is still required; we cannot check shared audiences or creators.

    We compare the sizes of genre coefficients **descriptively**. Different
    p-values are not evidence that two correlations differ, and overlapping
    genre membership prevents an independent-groups correlation comparison.
    If the band curves bend, a single rho is only an overall monotonic summary;
    rho near zero would not rule out a non-monotonic relationship.

    ### Result
    """)
    return


@app.cell
def _(RATING_LABELS, SELECTED_GENRES, THRESHOLDS, genre_samples, pd, stats):
    _results, _bands = [], []
    for _threshold in THRESHOLDS:
        for _genre in SELECTED_GENRES:
            _frame = genre_samples[_threshold].loc[genre_samples[_threshold]["genre"].eq(_genre)]
            assert _frame["tconst"].is_unique
            _rating = _frame["averageRating"].to_numpy(float)
            _votes = _frame["numVotes"].to_numpy(float)
            _log_votes = _frame["log10_votes"].to_numpy(float)
            if len(_frame) <= 500 or _frame["averageRating"].nunique() < 2 or _frame["numVotes"].nunique() < 2:
                raise ValueError("RQ2 needs large, nonconstant genre groups for the chosen approximation.")
            _rank = stats.spearmanr(_rating, _log_votes)
            _results.append({
                "minimum_votes": _threshold, "genre": _genre, "n_unique_films": len(_frame),
                "duplicate_ids": int(_frame["tconst"].duplicated().sum()),
                "distinct_rating_values": _frame["averageRating"].nunique(),
                "skew_votes": stats.skew(_votes, bias=False),
                "skew_log10_votes": stats.skew(_log_votes, bias=False),
                "pearson_raw_votes": stats.pearsonr(_rating, _votes).statistic,
                "pearson_log10_votes": stats.pearsonr(_rating, _log_votes).statistic,
                "spearman_rho": _rank.statistic,
                "p_raw": _rank.pvalue, "p_bonferroni": min(1., _rank.pvalue * 10),
            })
            _summary = _frame.groupby("rating_band", observed=False).agg(
                n=("tconst", "size"), median_votes=("numVotes", "median"),
                median_log10_votes=("log10_votes", "median"),
            ).reindex(RATING_LABELS).reset_index()
            _bands.append(_summary.assign(minimum_votes=_threshold, genre=_genre))
    rq2_results = pd.DataFrame(_results)
    rq2_bands = pd.concat(_bands, ignore_index=True)
    print("Correlation tests and shape diagnostics (Pearson alternatives are descriptive)")
    print(rq2_results.to_string(index=False, float_format=lambda _x: f"{_x:.6g}"))
    print("\nFixed rating bands: counts and median participation")
    print(rq2_bands.round(3).to_string(index=False))
    return rq2_bands, rq2_results


@app.cell
def _(MIN_VOTES, RATING_BINS, SELECTED_GENRES, THRESHOLDS, genre_samples, np, plt, rq2_bands, rq2_results):
    fig_rq2, _axes = plt.subplots(3, 2, figsize=(13, 14))
    _centers = np.array([(RATING_BINS[_i] + min(10, RATING_BINS[_i + 1])) / 2 for _i in range(6)])
    _main = genre_samples[MIN_VOTES]
    _ymin = np.log10(MIN_VOTES)
    _ymax = np.ceil(_main["log10_votes"].max() * 2) / 2
    for _ax, _genre in zip(_axes.flat, SELECTED_GENRES):
        _frame = _main.loc[_main["genre"].eq(_genre)]
        _hex = _ax.hexbin(
            _frame["averageRating"].to_numpy(float), _frame["log10_votes"].to_numpy(float),
            gridsize=25, mincnt=1, bins="log", cmap="Blues", extent=(1, 10, _ymin, _ymax),
        )
        fig_rq2.colorbar(_hex, ax=_ax, label="Films per hexagon")
        for _threshold, _color, _style in zip(THRESHOLDS, ["darkorange", "firebrick"], ["-", "--"]):
            _summary = rq2_bands.loc[
                rq2_bands["genre"].eq(_genre) & rq2_bands["minimum_votes"].eq(_threshold)
            ]
            _ax.plot(_centers, _summary["median_log10_votes"], marker="o", color=_color,
                     linestyle=_style, label=f"Band median, votes ≥{_threshold}")
        _rho = rq2_results.loc[
            rq2_results["genre"].eq(_genre) & rq2_results["minimum_votes"].eq(MIN_VOTES), "spearman_rho"
        ].iloc[0]
        _ax.set(xlabel="IMDb weighted average rating (1–10)", ylabel="log10(number of IMDb votes)",
                title=f"{_genre}: n={len(_frame):,}, rho={_rho:.3f}", xlim=(1, 10), ylim=(_ymin - .1, _ymax))
    _axes.flat[-1].axis("off")
    _handles, _labels = _axes.flat[0].get_legend_handles_labels()
    _axes.flat[-1].legend(_handles, _labels, loc="upper left", frameon=False)
    _axes.flat[-1].text(.02, .65,
        "Hexagons: main sample, all eligible movies.\n"
        "Lines: medians in the original fixed rating bands.\n"
        "Check the accompanying table for sparse bands.\n\n"
        "Genres overlap; each genre test counts a film once.\n"
        "log10 votes: 3 = 1,000; 4 = 10,000; 5 = 100,000.",
        transform=_axes.flat[-1].transAxes, va="top", fontsize=10)
    fig_rq2.suptitle("Rating and voting participation within five genres")
    fig_rq2.tight_layout()
    fig_rq2
    return


@app.cell(hide_code=True)
def _(MIN_VOTES, THRESHOLDS, mo, p_text, rq2_results):
    _main = rq2_results.loc[rq2_results["minimum_votes"].eq(MIN_VOTES)]
    _strongest = _main.loc[_main["spearman_rho"].idxmax()]
    _weakest = _main.loc[_main["spearman_rho"].idxmin()]
    _strict = rq2_results.loc[rq2_results["minimum_votes"].eq(THRESHOLDS[1])].set_index("genre")
    _all_positive = (_main["spearman_rho"] > 0).all()
    _direction = "positive in every genre" if _all_positive else "different in direction across genres"
    mo.md(f"""
    The plots show substantial vertical scatter, and the highest-rating bands
    need not continue the middle-band pattern. The skewness and Pearson columns
    show how transforming the long vote-count tail changes a straight-line
    summary; rank correlation reduces sensitivity to those count magnitudes,
    without making a bent relationship uniformly monotonic.

    ### Answer

    Rating and voting participation are {_direction} in the main sample, with
    the largest rank association in **{_strongest['genre']}**
    (rho=**{_strongest['spearman_rho']:.3f}**, n={int(_strongest['n_unique_films']):,},
    adjusted p={p_text(_strongest['p_bonferroni'])}) and the smallest in
    **{_weakest['genre']}** (rho={_weakest['spearman_rho']:.3f},
    n={int(_weakest['n_unique_films']):,}).
    At 500 votes those two correlations are
    {_strict.loc[_strongest['genre'], 'spearman_rho']:.3f} and
    {_strict.loc[_weakest['genre'], 'spearman_rho']:.3f}, respectively, so the
    table quantifies sensitivity rather than treating significance as effect size.
    These associations and descriptive genre differences do not show that better
    ratings cause more votes: eligibility truncates the vote range, and marketing,
    availability, release age and shared genre membership remain possible explanations.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---
    ## Question 3 — How do current ratings differ between release centuries within genres?

    ### Approach

    Within each genre, we compare the current ratings of 1901–2000 and 2001–2026
    releases using **two-sided Welch t-tests**, raw older-minus-newer mean gaps,
    Cohen's d, 95% intervals and boxplots (05a). We repeat at 500 votes and adjust
    across **five genres × two cutoffs = 10 mean tests** with Bonferroni; the
    family-95% intervals use individual confidence level 1 − .05/10.

    The checks report unique IDs, disjoint era membership, group sizes, SDs,
    skewness and median-centered Levene statistics for each comparison. Large
    within-era groups support a mean approximation despite bounded, skewed
    scores; Welch avoids equal-variance assumptions. Different genres overlap,
    so we describe variation in gaps without an independent-groups test between
    genres. Bonferroni remains valid when the separate tests are dependent.

    **Observable selection audit (06a).** Starting with *all IMDb-listed movies*
    in these year windows, including those without valid published ratings, we
    calculate four voting-status proportions **by decade within each genre**:
    no valid rating record, 1–199 votes, 200–499 votes, and at least 500 votes.
    Missing years or genre labels cannot enter a corresponding stratum, and their
    counts are reported. The 1900s start in 1901 and the 2020s end at our 2026
    snapshot; these edge decades are incomplete.

    For an interpretable selection diagnostic, we also test a **2 era × 4 status**
    table separately in each genre, reporting chi-square, degrees of freedom,
    expected-count checks, Cramer's V and n. These are a separate exploratory
    family of five Bonferroni-adjusted tests; we do not test sparse decade cells
    or pool repeated genre memberships. We only use the chi-square approximation
    when every expected cell is at least 5.

    This is a check on *observed inclusion*, not a correction or estimate of
    survivorship bias. It cannot identify films missing from IMDb, their ratings,
    the reasons ratings are absent, or historical audience opinions.

    ### Result
    """)
    return


@app.cell
def _(ERA_LABELS, SELECTED_GENRES, THRESHOLDS, genre_samples, np, pd, stats, welch_comparison):
    _results, _descriptions, _checks = [], [], []
    for _threshold in THRESHOLDS:
        for _genre in SELECTED_GENRES:
            _frame = genre_samples[_threshold].loc[
                genre_samples[_threshold]["genre"].eq(_genre)
            ].dropna(subset=["release_era"])
            assert _frame["tconst"].is_unique
            _era_groups = []
            _era_ids = []
            for _era in ERA_LABELS:
                _part = _frame.loc[_frame["release_era"].eq(_era)]
                _values = _part["averageRating"].to_numpy(float)
                _era_groups.append(_values)
                _era_ids.append(set(_part["tconst"]))
                _descriptions.append({
                    "minimum_votes": _threshold, "genre": _genre, "release_era": _era,
                    "n": len(_values), "mean": _values.mean(), "median": np.median(_values),
                    "sd": _values.std(ddof=1), "q25": np.quantile(_values, .25),
                    "q75": np.quantile(_values, .75), "skewness": stats.skew(_values, bias=False),
                })
            assert not _era_ids[0].intersection(_era_ids[1])
            _lev = stats.levene(*_era_groups, center="median")
            _checks.append({
                "minimum_votes": _threshold, "genre": _genre,
                "duplicate_ids": int(_frame["tconst"].duplicated().sum()),
                "films_in_both_eras": len(_era_ids[0].intersection(_era_ids[1])),
                "levene_W": _lev.statistic, "levene_p": _lev.pvalue,
                "minimum_group_n": min(map(len, _era_groups)),
            })
            _results.append({
                "minimum_votes": _threshold, "genre": _genre,
                **welch_comparison(_era_groups[0], _era_groups[1], family_size=10),
            })
    rq3_tests = pd.DataFrame(_results)
    rq3_descriptives = pd.DataFrame(_descriptions)
    rq3_checks = pd.DataFrame(_checks)
    print("Century distributions within each genre")
    print(rq3_descriptives.round(4).to_string(index=False))
    print("\nIndependent-unit, sample-size and variance checks")
    print(rq3_checks.to_string(index=False, float_format=lambda _x: f"{_x:.6g}"))
    print("\nWelch tests: older minus newer; family contains 10 tests")
    print(rq3_tests.to_string(index=False, float_format=lambda _x: f"{_x:.6g}"))
    return rq3_checks, rq3_descriptives, rq3_tests


@app.cell
def _(ERA_LABELS, MIN_VOTES, SELECTED_GENRES, THRESHOLDS, genre_samples, np, plt, rq3_tests):
    fig_rq3, _axes = plt.subplots(1, 2, figsize=(14, 6), gridspec_kw={"width_ratios": [1.6, 1]})
    _main = genre_samples[MIN_VOTES]
    _tick_labels = []
    for _i, _genre in enumerate(SELECTED_GENRES):
        _counts = []
        for _era, _offset, _color in zip(ERA_LABELS, [-.18, .18], ["steelblue", "darkorange"]):
            _values = _main.loc[_main["genre"].eq(_genre) & _main["release_era"].eq(_era), "averageRating"].to_numpy(float)
            _counts.append(len(_values))
            _boxes = _axes[0].boxplot([_values], positions=[_i + _offset], widths=.30,
                                     showfliers=False, patch_artist=True)
            _boxes["boxes"][0].set_facecolor(_color)
            _boxes["boxes"][0].set_alpha(.65)
        _tick_labels.append(f"{_genre}\nold n={_counts[0]:,}\nnew n={_counts[1]:,}")
    for _era, _color in zip(ERA_LABELS, ["steelblue", "darkorange"]):
        _axes[0].plot([], [], color=_color, linewidth=7, alpha=.65, label=_era)
    _axes[0].set_xticks(range(5), _tick_labels, rotation=15)
    _axes[0].set(xlabel="Genre membership (groups overlap)", ylabel="IMDb weighted average rating (1–10)",
                 title=f"Current rating distributions, votes ≥{MIN_VOTES}", ylim=(.8, 10.2), xlim=(-.6, 4.6))
    _axes[0].legend()
    for _threshold, _offset, _color in zip(THRESHOLDS, [-.08, .08], ["steelblue", "darkorange"]):
        _table = rq3_tests.loc[rq3_tests["minimum_votes"].eq(_threshold)].set_index("genre").reindex(SELECTED_GENRES)
        _axes[1].errorbar(_table["difference"], np.arange(5) + _offset,
                         xerr=np.array([_table["difference"] - _table["family_ci_low"],
                                       _table["family_ci_high"] - _table["difference"]]),
                         fmt="o", capsize=3, color=_color, label=f"Votes ≥{_threshold}")
    _axes[1].axvline(0, color="gray", linestyle="--")
    _axes[1].set_yticks(range(5), SELECTED_GENRES)
    _axes[1].invert_yaxis()
    _axes[1].set(xlabel="Older minus newer mean rating (points)", ylabel="Genre membership",
                 title="Mean gaps with family-95% intervals")
    _axes[1].legend()
    fig_rq3.suptitle("Release-century comparison; 2026 is incomplete")
    fig_rq3.tight_layout()
    fig_rq3
    return


@app.cell
def _(ERA_LABELS, SELECTED_GENRES, expand_selected_genres, movie_universe, np, pd, stats):
    VOTE_STATUS_LABELS = ["No valid rating record", "1–199 votes", "200–499 votes", "≥500 votes"]
    _selection = movie_universe[["tconst", "genres", "startYear", "numVotes", "valid_rating"]].copy()
    _selection["release_era"] = pd.Series(pd.NA, index=_selection.index, dtype="string")
    for _era, _lo, _hi in [(ERA_LABELS[0], 1901, 2000), (ERA_LABELS[1], 2001, 2026)]:
        _selection.loc[_selection["startYear"].between(_lo, _hi), "release_era"] = _era
    _selection["vote_status"] = np.select(
        [~_selection["valid_rating"], _selection["numVotes"].lt(200), _selection["numVotes"].lt(500)],
        VOTE_STATUS_LABELS[:3], default=VOTE_STATUS_LABELS[3],
    )
    selection_scope = pd.DataFrame([
        {"scope_check": "All listed movie records after ID checks", "n_movies": len(_selection)},
        {"scope_check": "Missing release year", "n_movies": int(_selection["startYear"].isna().sum())},
        {"scope_check": "Known year outside 1901–2026", "n_movies": int((_selection["startYear"].notna() & _selection["release_era"].isna()).sum())},
        {"scope_check": "In century windows but missing genres", "n_movies": int((_selection["release_era"].notna() & _selection["genres"].isna()).sum())},
    ])
    _selection = _selection.dropna(subset=["release_era"])
    _selection["decade"] = ((_selection["startYear"] // 10) * 10).astype(int)
    _memberships = expand_selected_genres(_selection)
    _decade_counts, _decade_pct, _era_rows, _tests = [], [], [], []
    for _genre in SELECTED_GENRES:
        _group = _memberships.loc[_memberships["genre"].eq(_genre)]
        assert _group["tconst"].is_unique
        _counts = pd.crosstab(_group["decade"], _group["vote_status"]).reindex(columns=VOTE_STATUS_LABELS, fill_value=0)
        _percent = _counts.div(_counts.sum(axis=1), axis=0) * 100
        _decade_counts.append(_counts.assign(n_movies=_counts.sum(axis=1), genre=_genre).reset_index())
        _decade_pct.append(_percent.assign(n_movies=_counts.sum(axis=1), genre=_genre).reset_index())
        _era_counts = pd.crosstab(_group["release_era"], _group["vote_status"]).reindex(index=ERA_LABELS, columns=VOTE_STATUS_LABELS, fill_value=0)
        for _era in ERA_LABELS:
            _row = _era_counts.loc[_era]
            _n = int(_row.sum())
            _era_rows.append({
                "genre": _genre, "release_era": _era, "n_listed_movies": _n,
                **{_s + "_pct": 100 * _row[_s] / _n for _s in VOTE_STATUS_LABELS},
                "eligible_200_pct": 100 * (_row[VOTE_STATUS_LABELS[2]] + _row[VOTE_STATUS_LABELS[3]]) / _n,
            })
        _chi2, _p, _df, _expected = stats.chi2_contingency(_era_counts, correction=False)
        _expected_ok = bool((_expected >= 5).all())
        _tests.append({
            "genre": _genre, "n_listed_movies": int(_era_counts.to_numpy().sum()),
            "minimum_expected": _expected.min(), "all_expected_ge_5": _expected_ok,
            "chi2": _chi2 if _expected_ok else np.nan,
            "df": _df, "p_raw": _p if _expected_ok else np.nan,
            "p_bonferroni": min(1., _p * 5) if _expected_ok else np.nan,
            "cramers_v": np.sqrt(_chi2 / _era_counts.to_numpy().sum()) if _expected_ok else np.nan,
        })
    selection_decade_counts = pd.concat(_decade_counts, ignore_index=True)
    selection_decade_pct = pd.concat(_decade_pct, ignore_index=True)
    selection_era_pct = pd.DataFrame(_era_rows)
    selection_tests = pd.DataFrame(_tests)
    print("Selection audit denominators (no vote filter applied)")
    print(selection_scope.to_string(index=False))
    print("\nDecade × voting-status counts within each genre")
    print(selection_decade_counts.to_string(index=False))
    print("\nWithin-decade percentages; denominator is all listed movies in that genre and decade")
    print(selection_decade_pct.round(2).to_string(index=False))
    print("\nCentury-level voting-status percentages")
    print(selection_era_pct.round(2).to_string(index=False))
    print("\nSeparate era × status chi-square checks; five-test exploratory family")
    print(selection_tests.to_string(index=False, float_format=lambda _x: f"{_x:.6g}"))
    return VOTE_STATUS_LABELS, selection_decade_counts, selection_decade_pct, selection_era_pct, selection_scope, selection_tests


@app.cell
def _(SELECTED_GENRES, VOTE_STATUS_LABELS, np, plt, selection_decade_pct):
    fig_selection, _axes = plt.subplots(3, 2, figsize=(14, 13))
    _colors = ["lightgray", "#9ecae1", "#4292c6", "#08519c"]
    for _ax, _genre in zip(_axes.flat, SELECTED_GENRES):
        _data = selection_decade_pct.loc[selection_decade_pct["genre"].eq(_genre)]
        _bottom = np.zeros(len(_data))
        for _status, _color in zip(VOTE_STATUS_LABELS, _colors):
            _ax.bar(np.arange(len(_data)), _data[_status], bottom=_bottom, color=_color, label=_status)
            _bottom += _data[_status].to_numpy()
        _ax.set_xticks(range(len(_data)), [f"{int(_d)}s" for _d in _data["decade"]], rotation=60)
        _ax.set(title=f"{_genre}: all listed movies in the year window",
                xlabel="Release decade (first and last incomplete)",
                ylabel="Percent of listed movies within decade", ylim=(0, 100))
    _axes.flat[-1].axis("off")
    _handles, _labels = _axes.flat[0].get_legend_handles_labels()
    _axes.flat[-1].legend(_handles, _labels, loc="upper left", frameon=False)
    _axes.flat[-1].text(.02, .60,
        "Denominators include movies without ratings.\n"
        "No valid rating record includes absent or invalid\n"
        "ratings; the loading audit separates those cases.\n\n"
        "This shows observable selection only.\n"
        "Films absent from IMDb remain invisible.\n"
        "Check the tables for each decade's film count.",
        transform=_axes.flat[-1].transAxes, va="top", fontsize=10)
    fig_selection.suptitle("Voting-status coverage by release decade and genre")
    fig_selection.tight_layout()
    fig_selection
    return


@app.cell(hide_code=True)
def _(ERA_LABELS, MIN_VOTES, mo, p_text, rq3_checks, rq3_tests, selection_era_pct, selection_tests):
    _main = rq3_tests.loc[rq3_tests["minimum_votes"].eq(MIN_VOTES)].set_index("genre")
    _horror, _documentary = _main.loc["Horror"], _main.loc["Documentary"]
    _selection = selection_era_pct.loc[selection_era_pct["genre"].eq("Horror")].set_index("release_era")
    _chi = selection_tests.set_index("genre").loc["Horror"]
    _positive = int((rq3_tests["difference"] > 0).sum())
    mo.md(f"""
    The smallest era/genre/cutoff group has
    **{int(rq3_checks['minimum_group_n'].min()):,} films**, with no repeated IDs
    within a test and no film in both eras. The SDs, skewness and boxplots show
    overlapping distributions; Welch accommodates unequal spreads, while the
    dependence and selection limitations remain.

    The selection audit gives context that the rating-only sample omits:
    **{_selection.loc[ERA_LABELS[0], 'eligible_200_pct']:.1f}%** of listed older
    Horror films and **{_selection.loc[ERA_LABELS[1], 'eligible_200_pct']:.1f}%** of
    newer ones reach 200 votes. For that genre, era and voting status have
    chi-square={_chi['chi2']:.2f}, df={int(_chi['df'])},
    adjusted p={p_text(_chi['p_bonferroni'])}, Cramer's V={_chi['cramers_v']:.3f},
    n={int(_chi['n_listed_movies']):,}, and minimum expected count
    {_chi['minimum_expected']:.1f}; the proportions and V convey magnitude
    rather than relying on the p-value alone.

    ### Answer

    Older eligible films have higher mean ratings in all {_positive} genre/cutoff
    comparisons, but the main-sample gap is **{_horror['difference']:.2f} points
    in Horror** (95% CI {_horror['ci95_low']:.2f} to {_horror['ci95_high']:.2f},
    d={_horror['cohens_d']:.2f}, adjusted p={p_text(_horror['p_bonferroni'])})
    compared with **{_documentary['difference']:.2f} in Documentary**
    (95% CI {_documentary['ci95_low']:.4f} to {_documentary['ci95_high']:.4f},
    d={_documentary['cohens_d']:.2f}, adjusted p={p_text(_documentary['p_bonferroni'])}).
    On the 1–10 score scale the Documentary gap is slight compared with its
    within-era spread and is not distinguishable from zero after adjustment,
    whereas the Horror gap is appreciably larger; both
    genres' distributions still overlap, and the table shows how each gap
    changes at 500 votes.
    These are current ratings of selected surviving titles, so neither the
    positive gaps nor agreement across cutoffs establishes historical superiority,
    nostalgia, or removal of survivorship bias.
    """)
    return


@app.cell(hide_code=True)
def _(MIN_VOTES, mo, rq1_tests, rq2_results, rq3_tests):
    _runtime = rq1_tests.loc[
        rq1_tests["minimum_votes"].eq(MIN_VOTES)
        & rq1_tests["first_band"].eq("150–360 min")
        & rq1_tests["second_band"].eq("30–<90 min")
    ].iloc[0]
    _correlations = rq2_results.loc[rq2_results["minimum_votes"].eq(MIN_VOTES)]
    _strongest = _correlations.loc[_correlations["spearman_rho"].idxmax()]
    _horror = rq3_tests.loc[rq3_tests["minimum_votes"].eq(MIN_VOTES) & rq3_tests["genre"].eq("Horror")].iloc[0]
    mo.md(f"""
    ---
    ## Summary of findings

    Longer movies have higher average current audience ratings in this sample,
    with the longest runtime group exceeding the shortest by
    **{_runtime['difference']:.2f} rating points**.
    Ratings and voting participation move together most clearly in
    **{_strongest['genre']}**, with an association score of
    **{_strongest['spearman_rho']:.2f}** on a scale from minus one to one.
    Older releases have higher average ratings within the selected genres,
    with the largest main-sample difference in Horror at
    **{_horror['difference']:.2f} points**.

    These findings describe patterns across movies rather than the views of
    individual voters. The runtime groups still contain many similarly rated
    films, so length alone is a limited guide to an individual movie's score.
    The relationship between scores and participation also bends in parts of
    the rating range, so a higher score does not always accompany more votes.
    Release-century differences vary by genre and should be judged by their
    size, rather than merely by whether a statistical test detects them.

    Requiring more votes changes which films are included and sometimes changes
    the strength of a pattern. Our coverage audit includes listed movies
    without ratings and shows how eligibility differs across release periods.
    The central limitation is selection: remembered older films and films that
    attract IMDb voters may differ from films we cannot observe or include,
    preventing claims about all movies or what caused their ratings.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Course methods and AI assistance

    Distribution diagnostics follow our 04b notebook; Welch comparisons and
    Cohen's d follow 05a; Pearson/Spearman comparisons follow 05b; contingency
    tables, expected-count checks and Cramer's V follow 06a; multiple-testing
    control follows 05a/06b. Bonferroni intervals use the same family sizes as
    the corresponding tests. No text method from 07 is needed to answer these
    questions, and no machine-learning method is used.

    AI assisted with drafting this notebook, expanding the supplied feedback
    notes, writing the analysis code and checking execution. Numerical prose
    is computed from this notebook's results. This records that assistance;
    each group member should be able to explain the methods and decisions.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---
    ## Decision log

    These are three analysis decisions for M2. Each alternative is actually run
    on the same snapshot; the tables and live numerical references below show
    the consequence rather than asserting that the choice makes no difference.
    """)
    return


@app.cell
def _(ALPHA, pd, rq1_tests, samples, stats):
    _alternatives = []
    for _row in rq1_tests.itertuples(index=False):
        _frame = samples[_row.minimum_votes]
        _first = _frame.loc[_frame["runtime_band"].eq(_row.first_band), "averageRating"].to_numpy(float)
        _second = _frame.loc[_frame["runtime_band"].eq(_row.second_band), "averageRating"].to_numpy(float)
        _pooled = stats.ttest_ind(_first, _second, equal_var=True)
        _interval = _pooled.confidence_interval(confidence_level=1 - ALPHA)
        _alternatives.append({
            "minimum_votes": _row.minimum_votes, "first_band": _row.first_band,
            "second_band": _row.second_band, "welch_t": _row.t,
            "welch_p_adjusted": _row.p_bonferroni,
            "pooled_t": _pooled.statistic, "pooled_p_adjusted": min(1., _pooled.pvalue * 12),
            "welch_ci95_width": _row.ci95_high - _row.ci95_low,
            "pooled_ci95_width": _interval.high - _interval.low,
        })
    rq1_alternative = pd.DataFrame(_alternatives)
    print("Executed alternative: equal-variance pairwise t-tests on identical film groups")
    print(rq1_alternative.to_string(index=False, float_format=lambda _x: f"{_x:.6g}"))
    return (rq1_alternative,)


@app.cell(hide_code=True)
def _(MIN_VOTES, mo, p_text, rq1_alternative, rq1_checks):
    _check = rq1_checks.loc[rq1_checks["minimum_votes"].eq(MIN_VOTES)].iloc[0]
    _contrast = rq1_alternative.loc[
        rq1_alternative["minimum_votes"].eq(MIN_VOTES)
        & rq1_alternative["first_band"].eq("150–360 min")
        & rq1_alternative["second_band"].eq("30–<90 min")
    ].iloc[0]
    mo.md(f"""
    ### Entry 1 — Allow unequal variances in runtime comparisons

    **Decision.** Use Welch pairwise tests with a twelve-test Bonferroni family
    to compare runtime means at both cutoffs, while retaining distribution plots.

    **Alternative.** Use ordinary equal-variance one-way ANOVA and pooled-variance
    pairwise t-tests on the same four bands. Both alternatives are executed above.

    **Evidence.** At 200 votes the largest/smallest group variance ratio is
    {_check['largest_to_smallest_variance']:.2f} and Levene's p is
    {p_text(_check['levene_p'])}; the Q–Q plots also show non-normal scores.
    Ordinary ANOVA reports F={_check['alternative_ANOVA_F']:.2f},
    df=(3, {int(_check['alternative_ANOVA_df_within']):,}),
    p={p_text(_check['alternative_ANOVA_p'])}, but it imposes a common variance
    and does not identify the differing bands.

    **Consequence.** For the longest-minus-shortest contrast, switching to the
    pooled alternative changes the ordinary 95% interval width from
    {_contrast['welch_ci95_width']:.4f} to {_contrast['pooled_ci95_width']:.4f}
    points, while leaving the observed mean gap unchanged. The executed table
    shows all adjusted p-values and interval-width changes; we choose Welch
    for its variance assumptions, not to obtain a smaller p-value.
    """)
    return


@app.cell(hide_code=True)
def _(MIN_VOTES, mo, rq2_results):
    _main = rq2_results.loc[rq2_results["minimum_votes"].eq(MIN_VOTES)]
    _example = _main.loc[_main["skew_votes"].idxmax()]
    mo.md(f"""
    ### Entry 2 — Use a rank summary and inspect the shape of participation

    **Decision.** Use Spearman's rho as the primary within-genre association,
    with log-vote hexbin plots and rating-band medians to retain visible shape.

    **Alternative.** Use Pearson's r with raw vote counts or with log10 votes
    as the primary association, emphasizing a straight-line relationship.
    Both coefficients are computed on exactly the same films in Question 2.

    **Evidence.** In {_example['genre']}, raw-vote skewness is
    {_example['skew_votes']:.2f}, versus {_example['skew_log10_votes']:.2f}
    after taking logs. The corresponding raw-vote Pearson coefficient is
    {_example['pearson_raw_votes']:.3f}, the log-vote coefficient is
    {_example['pearson_log10_votes']:.3f}, and the rank coefficient is
    {_example['spearman_rho']:.3f}; the hexbin and band-median plots show why
    linearity should not be assumed across the entire score range.

    **Consequence.** The Pearson alternatives change the reported strength by
    changing which count magnitudes and linear spacing matter. The rank summary
    avoids that dependence on a few extremely large counts, but loses information
    about the size of vote differences and can miss a non-monotonic pattern.
    We therefore show the alternatives and curves rather than using rho alone.
    """)
    return


@app.cell
def _(MIN_VOTES, THRESHOLDS, pd, rq1_tests, rq2_results, rq3_tests, sample_coverage):
    _rows = []
    for _threshold in THRESHOLDS:
        _coverage = sample_coverage.loc[sample_coverage["minimum_votes"].eq(_threshold)].iloc[0]
        _runtime = rq1_tests.loc[
            rq1_tests["minimum_votes"].eq(_threshold)
            & rq1_tests["first_band"].eq("150–360 min")
            & rq1_tests["second_band"].eq("30–<90 min")
        ].iloc[0]
        for _genre in rq3_tests.loc[rq3_tests["minimum_votes"].eq(_threshold), "genre"]:
            _association = rq2_results.loc[rq2_results["minimum_votes"].eq(_threshold) & rq2_results["genre"].eq(_genre)].iloc[0]
            _era = rq3_tests.loc[rq3_tests["minimum_votes"].eq(_threshold) & rq3_tests["genre"].eq(_genre)].iloc[0]
            _rows.append({
                "minimum_votes": _threshold, "master_movies": int(_coverage["master_movies"]),
                "genre": _genre, "RQ1_longest_minus_shortest": _runtime["difference"],
                "RQ2_rho": _association["spearman_rho"],
                "RQ3_older_minus_newer": _era["difference"], "RQ3_cohens_d": _era["cohens_d"],
            })
    threshold_effects = pd.DataFrame(_rows)
    print("Executed subset alternative: rerun all three questions at 500 rather than 200 votes")
    print(threshold_effects.round(4).to_string(index=False))
    return (threshold_effects,)


@app.cell(hide_code=True)
def _(MIN_VOTES, THRESHOLDS, mo, sample_coverage, threshold_effects):
    _coverage = sample_coverage.set_index("minimum_votes")
    _removed = int(_coverage.loc[MIN_VOTES, "master_movies"] - _coverage.loc[THRESHOLDS[1], "master_movies"])
    _fraction = _removed / _coverage.loc[MIN_VOTES, "master_movies"]
    _horror = threshold_effects.loc[threshold_effects["genre"].eq("Horror")].set_index("minimum_votes")
    _documentary = threshold_effects.loc[threshold_effects["genre"].eq("Documentary")].set_index("minimum_votes")
    mo.md(f"""
    ### Entry 3 — Keep the broader analysis subset and show the stricter alternative

    **Decision.** Report the 200-vote analysis as primary and repeat each
    question at 500 votes; interpret both as conditional subsets of IMDb titles.

    **Alternative.** Restrict the entire analysis to films with at least 500
    votes and report only that subset's answers.

    **Evidence.** The executed alternative excludes **{_removed:,} movies
    ({_fraction:.1%})** from the main master sample. Horror's older-minus-newer
    gap changes from {_horror.loc[MIN_VOTES, 'RQ3_older_minus_newer']:.3f} to
    {_horror.loc[THRESHOLDS[1], 'RQ3_older_minus_newer']:.3f} points; Documentary's
    changes from {_documentary.loc[MIN_VOTES, 'RQ3_older_minus_newer']:.3f} to
    {_documentary.loc[THRESHOLDS[1], 'RQ3_older_minus_newer']:.3f}. The table
    also reruns the runtime contrast and every genre's rating–vote association.

    **Consequence.** Reporting only the stricter alternative would narrow
    coverage and hide changes in magnitude even where directions agree.
    Retaining both exposes that sensitivity; it does not make the nested
    samples independent, establish individual-rating precision, or remove
    the selection documented by the decade voting-status audit.
    """)
    return


if __name__ == "__main__":
    app.run()
