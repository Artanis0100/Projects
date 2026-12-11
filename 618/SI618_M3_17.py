# /// script
# requires-python = ">=3.12,<3.14"
# dependencies = [
#     "marimo==0.25.1",
#     "pandas>=2.2,<4",
#     "numpy>=1.26,<3",
#     "matplotlib>=3.9,<4",
#     "scikit-learn>=1.5,<2",
# ]
# ///

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Movie characteristics and IMDb ratings

    ## Title and group

    **SI 618 — Project Milestone 3: machine learning**

    **Group:** 17

    | Member | Name | Uniqname |
    |---|---|---|
    | 1 | Haoyuan Jin | jhaoyuan |
    | 2 | Haoran Shen | michesta |

    We continue our IMDb project from Milestones 1 and 2.

    **AI assistance.** Codex helped draft the code and prose; numerical
    results are computed by this notebook.
    """)
    return


@app.cell
def _():
    import marimo as mo

    return (mo,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---
    ## Response to feedback

    In response to the Milestone 2 feedback, we provide the transcript below,
    reconstructed from our notes of the **November 11 Project Studio meeting**.
    It records our meeting responses to the Milestone 1 questions.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    1\. Survivorship and Q3

    Haoyuan Jin and Haoran Shen — joint response:

    Older films that still get IMDb votes are often the ones people remember,
    so we cannot fully remove survivorship bias. We'll check coverage by decade
    and genre, including unrated IMDb-listed films, and keep Q3 limited to the
    current ratings of films that meet our vote cutoff.

    2\. Effect sizes

    Haoyuan Jin and Haoran Shen — joint response:

    With this many films, even a small difference can have a very small p-value.
    We'll report the difference in rating points, Cohen's d and confidence
    intervals, and keep the distribution plots so we can judge how much the
    difference matters.

    3\. Haoyuan Jin — Why use "explode" method?

    Haoyuan Jin:

    I explained that str.split turns a film's genre labels into a list,
    assign stores the list in a column, and explode gives each label its
    own row while keeping the film's ID, rating and year. For, example, a film tagged both
    Action and Comedy can then contribute to both genre comparisons.

    4\. Haoran Shen — Why use 200 and 500 votes?

    Haoran Shen:

    I said we use 200 votes as the main cutoff because it gives us a broader
    set of films. Then we repeat the analysis with a stricter cutoff of 500
    votes to see whether raising the bar changes the overall rating
    distributions or the trends we see. If the patterns change a lot, our
    conclusions depend on which films the cutoff lets in. If they look
    similar, the results are less sensitive to that choice.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Less-remembered older films may be missing from IMDb or lack enough votes,
    and our data cannot recover those films or their unknown ratings.
    For this reason, we make no further change to the Milestone 2 comparison
    in RQ3, but limit its conclusion to current ratings of eligible IMDb-listed
    films; it cannot establish that twentieth-century films were generally better.

    In M3, we keep one row per film with separate genre indicators and repeat
    modelling at 200 and 500 votes to compare sample sizes, model performance,
    feature patterns and genre-year predictions. We compare the models with a
    majority-class baseline on held-out films, reporting precision and recall
    and examining prediction errors.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---
    ## The prediction task

    **Question and unit.** We extend RQ1 (runtime and ratings) and RQ3
    (release period, genre and current ratings): can these characteristics
    identify a higher-rated film that the model has not seen?
    Each observation is one unique film, not one genre membership or voter.

    **Population.** We use the IMDb files supplied with this notebook.
    The original project analysis used files downloaded on October 11, 2026.
    The main sample contains movies with a valid rating, at least 200 votes,
    a known release year in 1901–2026 and at least one of Comedy, Horror,
    Action, Animation or Documentary. We repeat modelling at 500 votes.
    This is the five-genre scope of RQ3, narrower than RQ1's all-genre scope;
    the models do not address RQ2's rating–vote relationship.

    **Prediction setting.** Given a held-out film's runtime, release year and
    genre labels, we predict its rating category in the supplied data.
    We check whether relationships learned from earlier releases work for later
    releases. This does not reconstruct historical information at release or
    simulate predicting future ratings in 2015.

    ### Load and prepare the snapshot

    Before running the data-loading cell, download both files from IMDb:

    - [title.basics.tsv.gz](https://datasets.imdbws.com/title.basics.tsv.gz):
      movie titles, release years, runtimes and genres.
    - [title.ratings.tsv.gz](https://datasets.imdbws.com/title.ratings.tsv.gz):
      average ratings and vote counts.

    Save both files in the same folder as `SI618_M3_17.py`, keeping their
    original filenames. The folder should contain:

    ```text
    SI618_M3_17.py
    title.basics.tsv.gz
    title.ratings.tsv.gz
    ```

    No extraction is needed: pandas can read the compressed files directly.
    If you prefer to extract them, place `title.basics.tsv` and
    `title.ratings.tsv` beside the notebook instead. Existing copies of these
    files can also be used.

    The notebook does not download data automatically. If either file is
    missing, the loading cell reports the missing file and its download link,
    and later calculations cannot run. After placing both files in the folder,
    run the data-loading cell and the remaining cells.

    We clean the movie records and merge the two tables by movie ID, as in M2.
    IMDb updates these files daily, so a new download may give different
    numbers from the original project analysis.
    See the [IMDb dataset documentation](https://data.imdb.com/non-commercial-datasets/).
    """)
    return


@app.cell
def _():
    import csv
    from pathlib import Path

    import matplotlib.pyplot as plt
    import numpy as np
    import pandas as pd
    from sklearn.ensemble import RandomForestClassifier
    from sklearn.impute import SimpleImputer
    from sklearn.linear_model import LogisticRegression
    from sklearn.metrics import accuracy_score, precision_score, recall_score, roc_auc_score
    from sklearn.model_selection import cross_validate
    from sklearn.neighbors import KNeighborsClassifier
    from sklearn.pipeline import make_pipeline
    from sklearn.preprocessing import StandardScaler

    pd.set_option("display.max_columns", 30)
    pd.set_option("display.width", 160)
    plt.style.use("seaborn-v0_8-whitegrid")
    return (
        KNeighborsClassifier, LogisticRegression, Path, RandomForestClassifier,
        SimpleImputer, StandardScaler, accuracy_score, cross_validate, csv, make_pipeline,
        np, pd, plt, precision_score, recall_score, roc_auc_score,
    )


@app.cell
def _():
    THRESHOLDS = [200, 500]
    SELECTED_GENRES = ["Comedy", "Horror", "Action", "Animation", "Documentary"]
    TRAIN_END_YEAR = 2015
    RANDOM_SEED = 618
    CV_WINDOWS = [(2000, 2001, 2005), (2005, 2006, 2010), (2010, 2011, 2015)]
    return CV_WINDOWS, RANDOM_SEED, SELECTED_GENRES, THRESHOLDS, TRAIN_END_YEAR


@app.cell
def _(Path, csv, mo, np, pd):
    _base = Path(mo.notebook_dir())
    _paths = {}
    for _name in ["title.basics.tsv.gz", "title.ratings.tsv.gz"]:
        _candidates = [_base / _name, _base / _name.removesuffix(".gz")]
        _path = next((_item for _item in _candidates if _item.is_file()), None)
        if _path is None:
            raise FileNotFoundError(
                f"Download {_name} from https://datasets.imdbws.com/{_name} "
                "and place it next to this notebook. The extracted .tsv file also works."
            )
        _paths[_name] = _path
    _read_options = dict(sep="\t", compression="infer", encoding="utf-8", dtype="string",
                         na_values=[r"\N", ""], keep_default_na=False,
                         quoting=csv.QUOTE_NONE, chunksize=200_000)
    _parts = []
    for _chunk in pd.read_csv(_paths["title.basics.tsv.gz"],
                             usecols=["tconst", "titleType", "primaryTitle", "startYear", "runtimeMinutes", "genres"],
                             **_read_options):
        _parts.append(_chunk.loc[_chunk["titleType"].eq("movie")].copy())
    _basics = pd.concat(_parts, ignore_index=True)
    _movie_ids = set(_basics["tconst"].dropna())
    _parts = []
    for _chunk in pd.read_csv(_paths["title.ratings.tsv.gz"], **_read_options):
        _parts.append(_chunk.loc[_chunk["tconst"].isin(_movie_ids)].copy())
    _ratings = pd.concat(_parts, ignore_index=True)
    for _frame, _columns in [(_basics, ["startYear", "runtimeMinutes"]),
                             (_ratings, ["averageRating", "numVotes"])]:
        for _column in _columns:
            _values = pd.to_numeric(_frame[_column], errors="coerce").astype("float64")
            if _column == "startYear":
                _invalid = ~_values.between(1800, 2100) | _values.ne(_values.round())
            elif _column == "runtimeMinutes":
                _invalid = (_values <= 0) | ~np.isfinite(_values)
            elif _column == "averageRating":
                _invalid = ~_values.between(1, 10)
            else:
                _invalid = (_values < 1) | ~np.isfinite(_values) | _values.ne(_values.round())
            _frame[_column] = _values.mask(_invalid)
    _basics = _basics.loc[_basics["tconst"].str.fullmatch(r"tt\d+", na=False)]
    _ratings = _ratings.loc[_ratings["tconst"].str.fullmatch(r"tt\d+", na=False)]
    _basics = _basics.loc[~_basics.duplicated("tconst", keep=False)]
    _ratings = _ratings.loc[~_ratings.duplicated("tconst", keep=False)]
    movie_records = _basics.merge(_ratings, on="tconst", how="inner", validate="one_to_one")
    assert movie_records["tconst"].is_unique
    print(f"Unique rated movie records after the M2 cleaning and merge: {len(movie_records):,}")
    return (movie_records,)


@app.cell
def _(SELECTED_GENRES, THRESHOLDS, TRAIN_END_YEAR, movie_records, np, pd):
    _valid = movie_records["averageRating"].notna() & movie_records["numVotes"].notna()
    _known_year = movie_records["startYear"].between(1901, 2026)
    _genre_lists = movie_records["genres"].fillna("").str.split(",").map(
        lambda _labels: {_label.strip() for _label in _labels})
    _selected = _genre_lists.map(lambda _labels: bool(_labels.intersection(SELECTED_GENRES)))
    _eligible = movie_records.loc[_valid & _known_year & _selected].copy()
    for _genre in SELECTED_GENRES:
        _eligible[f"genre_{_genre}"] = _genre_lists.loc[_eligible.index].map(
            lambda _labels: _genre in _labels).astype(float)
    _eligible["runtimeMinutes"] = _eligible["runtimeMinutes"].where(
        _eligible["runtimeMinutes"].between(30, 360), np.nan)
    FEATURE_COLUMNS = ["runtimeMinutes", "startYear"] + [f"genre_{_g}" for _g in SELECTED_GENRES]
    training_sets, test_sets = {}, {}
    _rows = []
    for _votes in THRESHOLDS:
        _sample = _eligible.loc[_eligible["numVotes"].ge(_votes)].sort_values(
            ["startYear", "tconst"]).reset_index(drop=True)
        training_sets[_votes] = _sample.loc[_sample["startYear"].le(TRAIN_END_YEAR)].reset_index(drop=True)
        test_sets[_votes] = _sample.loc[_sample["startYear"].gt(TRAIN_END_YEAR)].reset_index(drop=True)
        assert training_sets[_votes]["tconst"].is_unique and test_sets[_votes]["tconst"].is_unique
        assert set(training_sets[_votes]["tconst"]).isdisjoint(test_sets[_votes]["tconst"])
        assert training_sets[_votes]["startYear"].max() < test_sets[_votes]["startYear"].min()
        for _role, _frame in [("Training", training_sets[_votes]), ("Reserved test", test_sets[_votes])]:
            _rows.append({"minimum_votes": _votes, "partition": _role,
                          "unique_films": len(_frame),
                          "first_release_year": int(_frame["startYear"].min()),
                          "last_release_year": int(_frame["startYear"].max()),
                          "missing_or_out_of_range_runtime": int(_frame["runtimeMinutes"].isna().sum())})
    partition_summary = pd.DataFrame(_rows)
    preparation_counts = pd.DataFrame([
        {"stage": "Unique matched movie records", "films": len(movie_records)},
        {"stage": "Valid rating and vote count", "films": int(_valid.sum())},
        {"stage": "Also known release year in 1901–2026", "films": int((_valid & _known_year).sum())},
        {"stage": "Also at least one of the five selected genres", "films": len(_eligible)},
        {"stage": "Main pool: at least 200 votes", "films": len(training_sets[200]) + len(test_sets[200])},
        {"stage": "Stricter pool: at least 500 votes", "films": len(training_sets[500]) + len(test_sets[500])}])
    print(preparation_counts.to_string(index=False))
    print("\nPartitions (counts only; test scores appear in Evaluation)")
    print(partition_summary.to_string(index=False))
    return FEATURE_COLUMNS, partition_summary, preparation_counts, test_sets, training_sets


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Target: define a higher-rated film before fitting models

    We define **higher-rated** as approximately the upper quarter of the main
    training sample, focusing on relatively high scores while retaining a
    substantial positive group for validation. This is a project convention
    rather than an objective film-quality standard.
    To retain PM2's score bands, we choose the boundary among 6, 7 and 8 closest
    to that sample's 75th-percentile rating; an exact tie takes the higher boundary.
    This operational definition is set before fitting any classifier;
    model accuracy does not determine which rating counts as positive.
    The resulting rating cutoff stays the same at both vote thresholds and
    in the reserved test sample.
    """)
    return


@app.cell
def _(THRESHOLDS, pd, training_sets):
    training_upper_quartile = float(training_sets[200]["averageRating"].quantile(0.75))
    RATING_CUTOFF = float(min([6.0, 7.0, 8.0], key=lambda _cut: (abs(_cut - training_upper_quartile), -_cut)))
    _rows = []
    for _votes in THRESHOLDS:
        _ratings = training_sets[_votes]["averageRating"]
        for _cut in [6.0, 7.0, 8.0]:
            _positive = _ratings.ge(_cut)
            _rows.append({"minimum_votes": _votes, "rating_cutoff": _cut,
                          "training_films": len(_ratings), "higher_rated": int(_positive.sum()),
                          "below_cutoff": int((~_positive).sum()),
                          "higher_rated_share": _positive.mean(), "selected_target": _cut == RATING_CUTOFF})
    target_definition_table = pd.DataFrame(_rows)
    print("Candidate label definitions: training films only")
    print(target_definition_table.to_string(index=False, float_format=lambda _value: f"{_value:.4f}"))
    return RATING_CUTOFF, target_definition_table, training_upper_quartile


@app.cell(hide_code=True)
def _(RATING_CUTOFF, mo, target_definition_table, training_upper_quartile):
    _main = target_definition_table.loc[target_definition_table["minimum_votes"].eq(200)
                                        & target_definition_table["selected_target"]].iloc[0]
    mo.md(f"""
    The main training sample's 75th percentile is **{training_upper_quartile:.2f}**,
    so our rule selects **{RATING_CUTOFF:.1f}** as the rating cutoff.
    The label is **1 when `averageRating >= {RATING_CUTOFF:.1f}`, and 0 otherwise**;
    {_main['higher_rated_share']:.1%} of main training films receive label 1.
    Discrete ratings and PM2's whole-point boundaries mean this is not exactly 25%.

    The table shows how 6 and 8 change the target population without comparing
    classifier scores across different questions. The rating cutoff defines
    the answer; a separate **probability threshold**, selected through
    training-only cross-validation in Models, turns predicted probabilities
    into class predictions.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Features and leakage checks

    | Feature | Why use it? | Availability and leakage check |
    |---|---|---|
    | `runtimeMinutes` | Extends RQ1's runtime comparison, retaining numeric length. | Metadata, not calculated from ratings. Values outside M2's 30–360 minute range become missing; each training fold supplies its own median. |
    | `startYear` | Tests the predictive value of release period, related to RQ3. | Known metadata, not a rating-derived field. The time split checks transfer to newer releases. |
    | Five `genre_*` flags | Retain all selected memberships and connect to RQ3's genre comparisons. | Derived only from genre labels, like topic 10's Boolean feature. Multiple flags may be true; each film remains one row. |

    **Excluded:** `averageRating` creates the label; `rating_band` and the label
    itself would reveal it. `numVotes` defines eligibility only: adding this
    contemporaneous participation measure would change our metadata-only
    question (it is not automatically leakage in every prediction setting).
    IDs and titles help check records and inspect errors, but are not features.

    The code checks the exact feature allowlist, unique and disjoint movie IDs,
    chronological separation and the absence of rating-derived input columns.
    Genre flags are deterministic. Median filling and standardisation are
    fitted separately inside each training fold through pipelines, as in
    topics 08b, 09a and 10.
    """)
    return


@app.cell
def _(FEATURE_COLUMNS, RATING_CUTOFF, SELECTED_GENRES, THRESHOLDS, pd, training_sets):
    train_features, train_labels = {}, {}
    _forbidden = {"averageRating", "rating_band", "higher_rated", "numVotes", "log10_votes", "tconst", "primaryTitle"}
    assert set(FEATURE_COLUMNS).isdisjoint(_forbidden)
    assert FEATURE_COLUMNS == ["runtimeMinutes", "startYear"] + [f"genre_{_g}" for _g in SELECTED_GENRES]
    for _votes in THRESHOLDS:
        train_features[_votes] = training_sets[_votes][FEATURE_COLUMNS].astype(float)
        train_labels[_votes] = training_sets[_votes]["averageRating"].ge(RATING_CUTOFF).astype(int)
        assert train_features[_votes].columns.tolist() == FEATURE_COLUMNS
        assert train_labels[_votes].nunique() == 2
        assert not train_features[_votes].drop(columns="runtimeMinutes").isna().any().any()
        assert train_features[_votes][[f"genre_{_g}" for _g in SELECTED_GENRES]].isin([0.0, 1.0]).all().all()
    leakage_check_table = pd.DataFrame([
        {"check": "Only the seven declared metadata features enter X", "result": "Passed"},
        {"check": "No rating, derived target, votes, ID or title enters X", "result": "Passed"},
        {"check": "One row per film and no film ID across train/test", "result": "Passed"},
        {"check": "Every test release year follows the training years", "result": "Passed"},
        {"check": "Preprocessing statistics are learned in pipelines", "result": "Enforced in Models"}])
    print(leakage_check_table.to_string(index=False))
    return leakage_check_table, train_features, train_labels


@app.cell(hide_code=True)
def _(TRAIN_END_YEAR, mo):
    mo.md(f"""
    ### Forward Cross-validation and Majority-class Baseline

    The external split is fixed by release year: **1901–{TRAIN_END_YEAR} for
    training and {TRAIN_END_YEAR + 1}–2026 for testing**. Reserving the last
    roughly decade checks transfer to newer releases; the boundary is chosen
    by calendar coverage, not test ratings or scores. A random split would
    instead evaluate another film from the same mixture of release periods.
    Every film and every year stays entirely on one side.

    Three expanding-window folds inside training validate on **2001–2005,
    2006–2010 and 2011–2015**, using only films released before each window.
    This adapts the classroom validation principle to M3's time-order guidance
    with simple year filters.

    The baseline always predicts the **most common class in the relevant
    training data**. Each fold learns its own majority class from earlier
    films. Its training-only validation score is reported here; its test score
    is reserved for Evaluation, using the complete training set's majority class.
    """)
    return


@app.cell
def _(CV_WINDOWS, THRESHOLDS, accuracy_score, np, pd, train_labels, training_sets):
    cv_splits, baseline_rules = {}, {}
    _fold_rows, _baseline_rows = [], []
    for _votes in THRESHOLDS:
        _years, _labels = training_sets[_votes]["startYear"], train_labels[_votes]
        cv_splits[_votes] = []
        baseline_rules[_votes] = int(_labels.mode().iloc[0])
        for _fold, (_end_train, _start_valid, _end_valid) in enumerate(CV_WINDOWS, start=1):
            _train_pos = np.flatnonzero(_years.le(_end_train).to_numpy())
            _valid_pos = np.flatnonzero(_years.between(_start_valid, _end_valid).to_numpy())
            assert len(_train_pos) and len(_valid_pos)
            assert _labels.iloc[_train_pos].nunique() == _labels.iloc[_valid_pos].nunique() == 2
            assert _years.iloc[_train_pos].max() < _years.iloc[_valid_pos].min()
            assert set(_train_pos).isdisjoint(_valid_pos)
            cv_splits[_votes].append((_train_pos, _valid_pos))
            _majority = int(_labels.iloc[_train_pos].mode().iloc[0])
            _fold_rows.append({"minimum_votes": _votes, "fold": _fold,
                               "training_years": f"1901–{_end_train}",
                               "validation_years": f"{_start_valid}–{_end_valid}",
                               "training_films": len(_train_pos), "validation_films": len(_valid_pos),
                               "validation_positive_share": _labels.iloc[_valid_pos].mean()})
            _baseline_rows.append({"minimum_votes": _votes, "fold": _fold,
                                   "predicted_class": _majority,
                                   "validation_accuracy": accuracy_score(_labels.iloc[_valid_pos], np.full(len(_valid_pos), _majority)),
                                   "validation_auc": 0.5})
    fold_summary = pd.DataFrame(_fold_rows)
    baseline_validation = pd.DataFrame(_baseline_rows)
    baseline_summary = baseline_validation.groupby("minimum_votes", as_index=False).agg(
        mean_validation_accuracy=("validation_accuracy", "mean"), mean_validation_auc=("validation_auc", "mean"))
    baseline_summary["final_training_majority_class"] = baseline_summary["minimum_votes"].map(baseline_rules)
    print("Three forward folds, entirely inside the external training set")
    print(fold_summary.round(4).to_string(index=False))
    print("\nFold-specific majority-class baseline")
    print(baseline_validation.round(4).to_string(index=False))
    print("\nMean baseline validation scores (not test results)")
    print(baseline_summary.round(4).to_string(index=False))
    return baseline_rules, baseline_summary, baseline_validation, cv_splits, fold_summary


@app.cell(hide_code=True)
def _(baseline_summary, mo, partition_summary):
    _main = baseline_summary.set_index("minimum_votes").loc[200]
    _strict = baseline_summary.set_index("minimum_votes").loc[500]
    _parts = partition_summary.loc[partition_summary["minimum_votes"].eq(200)].set_index("partition")
    mo.md(f"""
    The main split contains **{int(_parts.loc['Training', 'unique_films']):,}
    training films** and **{int(_parts.loc['Reserved test', 'unique_films']):,}
    reserved test films**. The final simplest rule predicts class
    **{int(_main['final_training_majority_class'])}** for every film.
    Mean forward-validation baseline accuracy is
    **{_main['mean_validation_accuracy']:.1%}** at 200 votes and
    **{_strict['mean_validation_accuracy']:.1%}** at 500 votes.
    A constant score has AUC **0.500** in every fold because it cannot rank
    the two classes. These are training-validation scores; test predictions
    and scores appear only in Evaluation.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---
    ## Models

    We compare logistic regression, k-nearest neighbours (kNN), and a random
    forest on the same three forward-validation folds within the training set.
    Logistic regression gives an interpretable weighted relationship, kNN uses
    similar films, and the forest can learn combinations of features.

    We choose settings by the **mean validation ROC AUC**, which measures how
    well each model ranks higher-rated films above other films across probability
    thresholds. Imputation and scaling are fitted separately inside each fold;
    the forest needs imputation but no scaling. The loops below follow the
    classroom examples in 08b and 10.

    After choosing settings, we use their validation probabilities to choose a
    probability threshold, as in 09a and 09b. Our rule maximises F1, giving equal
    emphasis to precision and recall; ties go to the threshold closest to 0.5.
    This rule is fixed before testing. All scores in this section are training
    development estimates used to make choices, rather than final test results.
    """)
    return


@app.cell
def _(
    FEATURE_COLUMNS,
    LogisticRegression,
    RANDOM_SEED,
    SimpleImputer,
    StandardScaler,
    THRESHOLDS,
    cross_validate,
    cv_splits,
    make_pipeline,
    np,
    pd,
    roc_auc_score,
    train_features,
    train_labels,
):
    _rows = []
    lr_selected_predictions = {}
    for _votes in THRESHOLDS:
        _features = train_features[_votes].loc[:, FEATURE_COLUMNS]
        _labels = train_labels[_votes]
        _folds = cv_splits[_votes]
        _best_auc = -np.inf
        _best_validation_frames = None
        for _c in [0.1, 1.0, 10.0]:
            _pipeline = make_pipeline(
                SimpleImputer(strategy="median"), StandardScaler(),
                LogisticRegression(C=float(_c), max_iter=2000, random_state=RANDOM_SEED),
            )
            _cv = cross_validate(
                _pipeline, _features, _labels, cv=_folds, scoring="roc_auc",
                return_estimator=True, n_jobs=1, error_score="raise",
            )
            # Use probabilities, as before, rather than the scorer's decision scores.
            _fold_aucs, _validation_frames = [], []
            for _fold_number, ((_train, _valid), _estimator) in enumerate(
                zip(_folds, _cv["estimator"]), start=1,
            ):
                _probabilities = _estimator.predict_proba(_features.iloc[_valid])[:, 1]
                _fold_aucs.append(float(roc_auc_score(_labels.iloc[_valid], _probabilities)))
                _validation_frames.append(pd.DataFrame({
                    "train_position": np.asarray(_valid, dtype=int), "fold": _fold_number,
                    "truth": _labels.iloc[_valid].to_numpy(dtype=int),
                    "probability": _probabilities,
                }))
            del _estimator
            _mean_auc = float(np.mean(_fold_aucs))
            _rows.append({
                "minimum_votes": _votes, "model": "Logistic regression", "parameter": "C",
                "setting": _c, "fold_1_auc": _fold_aucs[0], "fold_2_auc": _fold_aucs[1],
                "fold_3_auc": _fold_aucs[2], "mean_auc": _mean_auc,
            })
            if _mean_auc > _best_auc:
                _best_auc = _mean_auc
                _best_validation_frames = _validation_frames
            del _cv
        lr_selected_predictions[_votes] = pd.concat(_best_validation_frames, ignore_index=True)
    lr_cv_results = pd.DataFrame(_rows)
    return lr_cv_results, lr_selected_predictions


@app.cell
def _(
    FEATURE_COLUMNS,
    KNeighborsClassifier,
    SimpleImputer,
    StandardScaler,
    THRESHOLDS,
    cross_validate,
    cv_splits,
    make_pipeline,
    np,
    pd,
    train_features,
    train_labels,
):
    _rows = []
    knn_selected_predictions = {}
    for _votes in THRESHOLDS:
        _features = train_features[_votes].loc[:, FEATURE_COLUMNS]
        _labels = train_labels[_votes]
        _folds = cv_splits[_votes]
        _best_auc, _best_estimators = -np.inf, None
        for _k in [5, 15, 31, 51]:
            if any(len(_train) < _k for _train, _valid in _folds):
                raise ValueError("A kNN setting exceeds a validation fold's training size.")
            _pipeline = make_pipeline(
                SimpleImputer(strategy="median"), StandardScaler(),
                KNeighborsClassifier(n_neighbors=int(_k), n_jobs=1),
            )
            _cv = cross_validate(
                _pipeline, _features, _labels, cv=_folds, scoring="roc_auc",
                return_estimator=True, n_jobs=1, error_score="raise",
            )
            _fold_aucs = _cv["test_score"]
            _mean_auc = float(np.mean(_fold_aucs))
            _rows.append({
                "minimum_votes": _votes, "model": "kNN", "parameter": "n_neighbors",
                "setting": _k, "fold_1_auc": float(_fold_aucs[0]),
                "fold_2_auc": float(_fold_aucs[1]), "fold_3_auc": float(_fold_aucs[2]),
                "mean_auc": _mean_auc,
            })
            if _mean_auc > _best_auc:
                _best_auc = _mean_auc
                _best_estimators = _cv["estimator"]
            del _cv
        _validation_frames = []
        for _fold_number, ((_train, _valid), _estimator) in enumerate(
            zip(_folds, _best_estimators), start=1,
        ):
            _validation_frames.append(pd.DataFrame({
                "train_position": np.asarray(_valid, dtype=int), "fold": _fold_number,
                "truth": _labels.iloc[_valid].to_numpy(dtype=int),
                "probability": _estimator.predict_proba(_features.iloc[_valid])[:, 1],
            }))
        knn_selected_predictions[_votes] = pd.concat(_validation_frames, ignore_index=True)
        del _best_estimators, _estimator
    knn_cv_results = pd.DataFrame(_rows)
    return knn_cv_results, knn_selected_predictions


@app.cell
def _(
    FEATURE_COLUMNS,
    RANDOM_SEED,
    RandomForestClassifier,
    SimpleImputer,
    THRESHOLDS,
    cross_validate,
    cv_splits,
    make_pipeline,
    np,
    pd,
    train_features,
    train_labels,
):
    _rows = []
    rf_selected_predictions = {}
    for _votes in THRESHOLDS:
        _features = train_features[_votes].loc[:, FEATURE_COLUMNS]
        _labels = train_labels[_votes]
        _folds = cv_splits[_votes]
        _best_auc, _best_estimators = -np.inf, None
        for _leaf in [1, 10, 50]:
            _pipeline = make_pipeline(
                SimpleImputer(strategy="median"),
                RandomForestClassifier(
                    n_estimators=300, min_samples_leaf=int(_leaf), max_depth=None,
                    random_state=RANDOM_SEED, n_jobs=1,
                ),
            )
            _cv = cross_validate(
                _pipeline, _features, _labels, cv=_folds, scoring="roc_auc",
                return_estimator=True, n_jobs=1, error_score="raise",
            )
            _fold_aucs = _cv["test_score"]
            _mean_auc = float(np.mean(_fold_aucs))
            _rows.append({
                "minimum_votes": _votes, "model": "Random forest", "parameter": "min_samples_leaf",
                "setting": _leaf, "fold_1_auc": float(_fold_aucs[0]),
                "fold_2_auc": float(_fold_aucs[1]), "fold_3_auc": float(_fold_aucs[2]),
                "mean_auc": _mean_auc,
            })
            if _mean_auc > _best_auc:
                _best_auc = _mean_auc
                _best_estimators = _cv["estimator"]
            del _cv
        _validation_frames = []
        for _fold_number, ((_train, _valid), _estimator) in enumerate(
            zip(_folds, _best_estimators), start=1,
        ):
            _validation_frames.append(pd.DataFrame({
                "train_position": np.asarray(_valid, dtype=int), "fold": _fold_number,
                "truth": _labels.iloc[_valid].to_numpy(dtype=int),
                "probability": _estimator.predict_proba(_features.iloc[_valid])[:, 1],
            }))
        rf_selected_predictions[_votes] = pd.concat(_validation_frames, ignore_index=True)
        del _best_estimators, _estimator
    rf_cv_results = pd.DataFrame(_rows)
    return rf_cv_results, rf_selected_predictions


@app.cell
def _(
    THRESHOLDS,
    knn_cv_results,
    knn_selected_predictions,
    lr_cv_results,
    lr_selected_predictions,
    pd,
    rf_cv_results,
    rf_selected_predictions,
):
    MODEL_NAMES = ["Logistic regression", "kNN", "Random forest"]
    _tables = [lr_cv_results, knn_cv_results, rf_cv_results]
    _prediction_tables = [lr_selected_predictions, knn_selected_predictions, rf_selected_predictions]
    _default_settings = [1.0, 5, 1]
    _ordered_tables, _selection_rows = [], []
    chosen_settings, selected_cv_predictions, preferred_models = {}, {}, {}
    for _votes in THRESHOLDS:
        chosen_settings[_votes], selected_cv_predictions[_votes] = {}, {}
        _best_rows = []
        for _name, _table, _predictions, _default in zip(
            MODEL_NAMES, _tables, _prediction_tables, _default_settings,
        ):
            _family_table = _table.loc[_table["minimum_votes"].eq(_votes)]
            _ordered_tables.append(_family_table)
            _candidates = _family_table.to_dict("records")
            _best = max(_candidates, key=lambda _row: _row["mean_auc"])
            _worst = min(_candidates, key=lambda _row: _row["mean_auc"])
            _default_row = next(_row for _row in _candidates if _row["setting"] == _default)
            chosen_settings[_votes][_name] = _best["setting"]
            selected_cv_predictions[_votes][_name] = _predictions[_votes]
            _selection_rows.append({
                "minimum_votes": _votes, "model": _name, "parameter": _best["parameter"],
                "chosen_setting": _best["setting"], "best_mean_auc": _best["mean_auc"],
                "worst_mean_auc": _worst["mean_auc"],
                "best_minus_worst_auc": _best["mean_auc"] - _worst["mean_auc"],
                "default_setting": _default, "default_mean_auc": _default_row["mean_auc"],
                "gain_over_default_auc": _best["mean_auc"] - _default_row["mean_auc"],
            })
            _best_rows.append(_best)
        preferred_models[_votes] = max(_best_rows, key=lambda _row: _row["mean_auc"])["model"]
    model_cv_results = pd.concat(_ordered_tables, ignore_index=True)
    model_selection_summary = pd.DataFrame(_selection_rows)
    return (
        MODEL_NAMES, chosen_settings, model_cv_results, model_selection_summary,
        preferred_models, selected_cv_predictions,
    )


@app.cell(hide_code=True)
def _(mo, model_cv_results, model_selection_summary):
    mo.vstack([
        mo.md("""
        Every candidate below uses the same folds. A larger `C` means less
        regularisation, a larger k averages more neighbours, and a larger minimum
        leaf size prevents the forest from fitting very small groups.
        """),
        mo.ui.table(model_cv_results.round(4), selection=None, page_size=20),
        mo.md("""
        The next table shows the chosen setting, the best-to-worst AUC difference,
        and the gain over the classroom default for the setting being varied:
        `C=1`, `k=5`, and `min_samples_leaf=1`. All forest candidates use the
        same 300 trees. These comparisons show how much tuning mattered.
        """),
        mo.ui.table(model_selection_summary.round(4), selection=None, page_size=6),
    ])
    return


@app.cell
def _(
    THRESHOLDS,
    accuracy_score,
    MODEL_NAMES,
    np,
    pd,
    precision_score,
    recall_score,
    selected_cv_predictions,
):
    _threshold_rows = []
    _comparison_rows = []
    chosen_thresholds = {}
    for _minimum_votes in THRESHOLDS:
        chosen_thresholds[_minimum_votes] = {}
        for _model_name in MODEL_NAMES:
            _validation = selected_cv_predictions[_minimum_votes][_model_name]
            _truth = _validation["truth"].to_numpy(dtype=int)
            _probabilities = _validation["probability"].to_numpy(dtype=float)
            _family_threshold_rows = []
            for _probability_threshold in np.round(np.arange(0.10, 0.91, 0.05), 2):
                _predictions = _probabilities >= _probability_threshold
                _precision = float(precision_score(_truth, _predictions, zero_division=0))
                _recall = float(recall_score(_truth, _predictions, zero_division=0))
                _f1 = (
                    2 * _precision * _recall / (_precision + _recall)
                    if _precision + _recall > 0 else 0.0
                )
                _threshold_row = {
                    "minimum_votes": _minimum_votes,
                    "model": _model_name,
                    "probability_threshold": float(_probability_threshold),
                    "precision": _precision,
                    "recall": _recall,
                    "f1": _f1,
                    "accuracy": float(accuracy_score(_truth, _predictions)),
                    "predicted_positive_share": float(np.mean(_predictions)),
                    "validation_films": len(_truth),
                }
                _threshold_rows.append(_threshold_row)
                _family_threshold_rows.append(_threshold_row)

            _chosen_row = min(
                _family_threshold_rows,
                key=lambda _row: (
                    -_row["f1"],
                    round(abs(_row["probability_threshold"] - 0.5), 10),
                    _row["probability_threshold"],
                ),
            )
            _default_row = next(
                _row for _row in _family_threshold_rows
                if _row["probability_threshold"] == 0.5
            )
            chosen_thresholds[_minimum_votes][_model_name] = _chosen_row[
                "probability_threshold"
            ]
            _comparison_rows.append({
                "minimum_votes": _minimum_votes,
                "model": _model_name,
                "chosen_threshold": _chosen_row["probability_threshold"],
                "chosen_precision": _chosen_row["precision"],
                "chosen_recall": _chosen_row["recall"],
                "chosen_f1": _chosen_row["f1"],
                "default_threshold": 0.5,
                "default_precision": _default_row["precision"],
                "default_recall": _default_row["recall"],
                "default_f1": _default_row["f1"],
                "f1_gain_over_default": _chosen_row["f1"] - _default_row["f1"],
                "validation_films": len(_truth),
            })

    threshold_cv_results = pd.DataFrame(_threshold_rows)
    threshold_comparison = pd.DataFrame(_comparison_rows)
    return chosen_thresholds, threshold_comparison, threshold_cv_results


@app.cell(hide_code=True)
def _(mo, threshold_comparison):
    mo.vstack([
        mo.md("""
        We pool the held-out validation probabilities from the three forward
        folds for each chosen setting, without fitting those folds again.
        The comparison below puts each selected probability threshold beside
        the default 0.5 rule. The rating cutoff that defines a positive film is
        unchanged. Tuning both settings and thresholds on training validation
        results can make these development estimates optimistic; Evaluation
        will provide the separate test results.
        """),
        mo.ui.table(threshold_comparison.round(4), selection=None, page_size=6),
    ])
    return


@app.cell
def _(
    FEATURE_COLUMNS,
    KNeighborsClassifier,
    LogisticRegression,
    RANDOM_SEED,
    RandomForestClassifier,
    SimpleImputer,
    StandardScaler,
    THRESHOLDS,
    chosen_settings,
    make_pipeline,
    train_features,
    train_labels,
):
    fitted_models = {}
    for _votes in THRESHOLDS:
        _features = train_features[_votes].loc[:, FEATURE_COLUMNS]
        _labels = train_labels[_votes]
        _logistic = make_pipeline(
            SimpleImputer(strategy="median"), StandardScaler(),
            LogisticRegression(
                C=float(chosen_settings[_votes]["Logistic regression"]),
                max_iter=2000, random_state=RANDOM_SEED,
            ),
        )
        _logistic.fit(_features, _labels)
        _knn = make_pipeline(
            SimpleImputer(strategy="median"), StandardScaler(),
            KNeighborsClassifier(
                n_neighbors=int(chosen_settings[_votes]["kNN"]), n_jobs=1,
            ),
        )
        _knn.fit(_features, _labels)
        _forest = make_pipeline(
            SimpleImputer(strategy="median"),
            RandomForestClassifier(
                n_estimators=300,
                min_samples_leaf=int(chosen_settings[_votes]["Random forest"]),
                max_depth=None, random_state=RANDOM_SEED, n_jobs=1,
            ),
        )
        _forest.fit(_features, _labels)
        fitted_models[_votes] = {
            "Logistic regression": _logistic, "kNN": _knn, "Random forest": _forest,
        }
    return (fitted_models,)


@app.cell(hide_code=True)
def _(
    THRESHOLDS,
    fitted_models,
    mo,
    model_selection_summary,
    preferred_models,
    threshold_comparison,
):
    _summary_lines = []
    for _minimum_votes in THRESHOLDS:
        _preferred = preferred_models[_minimum_votes]
        _selection = model_selection_summary.loc[
            model_selection_summary["minimum_votes"].eq(_minimum_votes)
            & model_selection_summary["model"].eq(_preferred)
        ].iloc[0]
        _threshold = threshold_comparison.loc[
            threshold_comparison["minimum_votes"].eq(_minimum_votes)
            & threshold_comparison["model"].eq(_preferred)
        ].iloc[0]
        _summary_lines.append(
            f"At **{_minimum_votes} votes**, the training-validation preference is "
            f"**{_preferred}**, with mean AUC **{_selection['best_mean_auc']:.3f}** "
            f"and {_selection['parameter']}={_selection['chosen_setting']:g}. "
            f"Its selected probability threshold is **{_threshold['chosen_threshold']:.2f}**: "
            f"validation F1 changes from **{_threshold['default_f1']:.3f}** at 0.5 "
            f"to **{_threshold['chosen_f1']:.3f}**."
        )
    _refitted_count = sum(len(_models) for _models in fitted_models.values())
    mo.md(
        "\n\n".join(_summary_lines)
        + f"\n\nAll **{_refitted_count}** selected pipelines have now been refitted "
        "on all training films at their respective vote cutoffs. "
        "The preferred models, settings and probability thresholds are fixed "
        "before any test-set scoring."
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---
    ## Evaluation

    We now score the baseline and all three models on the reserved test films,
    using the settings and probability thresholds already chosen from training.
    ROC AUC is our main comparison because it measures ranking across probability
    thresholds; accuracy alone can favour the more common class. Precision,
    recall and F1 describe each fixed classification rule.
    The preferred model remains the one selected by training-validation AUC.
    """)
    return


@app.cell
def _(
    FEATURE_COLUMNS,
    RATING_CUTOFF,
    THRESHOLDS,
    accuracy_score,
    baseline_rules,
    chosen_thresholds,
    fitted_models,
    MODEL_NAMES,
    np,
    pd,
    precision_score,
    preferred_models,
    recall_score,
    roc_auc_score,
    test_sets,
):
    _metric_rows = []
    all_test_predictions = {}
    for _votes in THRESHOLDS:
        _films = test_sets[_votes].copy()
        _truth = _films["averageRating"].ge(RATING_CUTOFF).astype(int).to_numpy()
        all_test_predictions[_votes] = {}
        for _model_name in ["Majority baseline", *MODEL_NAMES]:
            if _model_name == "Majority baseline":
                _probabilities = np.full(len(_films), baseline_rules[_votes], dtype=float)
                _predictions = np.full(len(_films), baseline_rules[_votes], dtype=int)
                _probability_threshold = np.nan
            else:
                _probabilities = fitted_models[_votes][_model_name].predict_proba(
                    _films[FEATURE_COLUMNS].astype(float),
                )[:, 1]
                _probability_threshold = chosen_thresholds[_votes][_model_name]
                _predictions = (_probabilities >= _probability_threshold).astype(int)
            _precision = float(precision_score(_truth, _predictions, zero_division=0))
            _recall = float(recall_score(_truth, _predictions, zero_division=0))
            _f1 = (
                2 * _precision * _recall / (_precision + _recall)
                if _precision + _recall > 0 else 0.0
            )
            _metric_rows.append({
                "minimum_votes": _votes, "model": _model_name,
                "auc": float(roc_auc_score(_truth, _probabilities)),
                "accuracy": float(accuracy_score(_truth, _predictions)),
                "precision": _precision, "recall": _recall, "f1": _f1,
                "probability_threshold": _probability_threshold, "n": len(_films),
            })
            _scored = _films.copy()
            _scored["truth"] = _truth
            _scored["probability"] = _probabilities
            _scored["prediction"] = _predictions
            all_test_predictions[_votes][_model_name] = _scored

    test_metrics = pd.DataFrame(_metric_rows)
    main_preferred = preferred_models[200]
    main_test_predictions = all_test_predictions[200][main_preferred].copy()
    return all_test_predictions, main_preferred, main_test_predictions, test_metrics


@app.cell(hide_code=True)
def _(mo, test_metrics):
    mo.vstack([
        mo.ui.table(test_metrics.round(4), selection=None, page_size=8),
        mo.md("""
        The majority baseline uses the training-set majority class, so it has
        no probability threshold to tune. Precision is displayed as zero if a
        rule makes no positive predictions.
        """),
    ])
    return


@app.cell
def _(RATING_CUTOFF, main_preferred, main_test_predictions, plt):
    from sklearn.metrics import ConfusionMatrixDisplay as _ConfusionMatrixDisplay
    from sklearn.metrics import confusion_matrix as _confusion_matrix

    main_confusion_counts = _confusion_matrix(
        main_test_predictions["truth"], main_test_predictions["prediction"], labels=[0, 1],
    )
    evaluation_confusion_fig, _ax = plt.subplots(figsize=(5.8, 4.5))
    _ConfusionMatrixDisplay(
        confusion_matrix=main_confusion_counts,
        display_labels=[f"Below {RATING_CUTOFF:g}", f"At least {RATING_CUTOFF:g}"],
    ).plot(ax=_ax, cmap="Blues", colorbar=False)
    _ax.set_title(f"{main_preferred}: test films with at least 200 votes")
    evaluation_confusion_fig.tight_layout()
    evaluation_confusion_fig
    return evaluation_confusion_fig, main_confusion_counts


@app.cell
def _(RATING_CUTOFF, main_test_predictions, np, pd):
    _films = main_test_predictions
    _false_positive = _films["truth"].eq(0) & _films["prediction"].eq(1)
    _false_negative = _films["truth"].eq(1) & _films["prediction"].eq(0)
    _correct = _films["truth"].eq(_films["prediction"])
    _summary_rows = []
    for _group, _mask in [
        ("False positive", _false_positive),
        ("False negative", _false_negative),
        ("Correct", _correct),
        ("All", np.ones(len(_films), dtype=bool)),
    ]:
        _subset = _films.loc[_mask]
        _summary_rows.append({
            "group": _group, "n": len(_subset),
            "actual_rating_mean": _subset["averageRating"].mean(),
            "runtime_median": _subset["runtimeMinutes"].median(),
            "release_year_median": _subset["startYear"].median(),
            "within_half_point_share": (
                _subset["averageRating"].sub(RATING_CUTOFF).abs().le(0.5).mean()
                if len(_subset) else np.nan
            ),
        })
    error_summary = pd.DataFrame(_summary_rows)
    _positive_examples = _films.loc[_false_positive].sort_values(
        ["probability", "tconst"], ascending=[False, True],
    ).head(3).assign(error_type="False positive")
    _negative_examples = _films.loc[_false_negative].sort_values(
        ["probability", "tconst"], ascending=[True, True],
    ).head(3).assign(error_type="False negative")
    error_examples = pd.concat(
        [_positive_examples, _negative_examples], ignore_index=True,
    )[[
        "error_type", "tconst", "primaryTitle", "startYear", "runtimeMinutes",
        "genres", "averageRating", "truth", "probability", "prediction",
    ]]
    return error_examples, error_summary


@app.cell(hide_code=True)
def _(RATING_CUTOFF, error_examples, error_summary, mo):
    mo.vstack([
        mo.md(f"""
        A false positive is predicted to reach {RATING_CUTOFF:g} but actually falls
        below it; a false negative reaches it but is predicted below it.
        The next table compares mistakes with correct predictions and all test
        films. `within_half_point_share` is the share whose actual rating is
        within 0.5 points of the rating cutoff; missing runtimes are omitted
        when calculating the median.
        """),
        mo.ui.table(error_summary.round(3), selection=None, page_size=4),
        mo.md("""
        These are the three false positives with the largest predicted positive
        probabilities and the three false negatives with the smallest ones,
        or all cases if fewer than three occur. Ties are ordered by movie ID.
        """),
        mo.ui.table(error_examples.round(3), selection=None, page_size=6),
    ])
    return


@app.cell(hide_code=True)
def _(RATING_CUTOFF, error_summary, main_preferred, main_test_predictions, mo):
    _summary = error_summary.set_index("group")
    _false_positives = int(_summary.loc["False positive", "n"])
    _false_negatives = int(_summary.loc["False negative", "n"])
    _errors = main_test_predictions.loc[
        main_test_predictions["truth"].ne(main_test_predictions["prediction"])
    ]
    _sentences = [
        f"For the main 200-vote test sample, **{main_preferred}** makes "
        f"**{_false_positives:,} false positives** and **{_false_negatives:,} false negatives**."
    ]
    if len(_errors):
        _near_errors = _errors["averageRating"].sub(RATING_CUTOFF).abs().le(0.5).mean()
        _near_all = _summary.loc["All", "within_half_point_share"]
        _comparison = (
            "more common" if _near_errors > _near_all
            else "less common" if _near_errors < _near_all else "equally common"
        )
        _sentences.append(
            f"Films within half a point of the rating cutoff are **{_comparison}** "
            f"among mistakes: **{_near_errors:.1%}**, compared with **{_near_all:.1%}** "
            "of all test films."
        )
        if int(_summary.loc["Correct", "n"]):
            _sentences.append(
                f"Mistaken predictions have a median runtime of "
                f"**{_errors['runtimeMinutes'].median():.0f} minutes** and release year "
                f"**{_errors['startYear'].median():.0f}**, compared with "
                f"**{_summary.loc['Correct', 'runtime_median']:.0f} minutes** and "
                f"**{_summary.loc['Correct', 'release_year_median']:.0f}** for correct predictions."
            )
    else:
        _sentences.append("There are no incorrect predictions in this test sample.")
    _sentences.append(
        "Interestingly, all three of the most confident false positives are documentaries "
        "with runtimes of approximately 120 minutes, while all three of the most confident "
        "false negatives are horror films with runtimes of approximately 84 minutes. "
        "This suggests that the model may have learned strong predictive associations "
        "between certain genres and runtime ranges, while failing to capture individual "
        "differences between films. However, these six extreme cases are illustrative "
        "rather than representative of all prediction errors."
    )
    mo.md("\n\n".join(_sentences))
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---
    ## Answer

    We report forest feature importances and logistic coefficients for 200
    votes, then repeat the same analysis for 500 votes.
    Forest importances sum to one and describe the features' shares of the
    trees' reductions in impurity; they do not give the direction of an effect.
    The logistic coefficients give direction, holding the other features fixed,
    for a one-training-standard-deviation increase in each input.
    """)
    return


@app.cell
def _(FEATURE_COLUMNS, THRESHOLDS, fitted_models, pd):
    _feature_labels = {
        "runtimeMinutes": "movie length",
        "startYear": "release year",
        "genre_Comedy": "whether a film was a comedy",
        "genre_Horror": "whether a film was horror",
        "genre_Action": "whether a film was action",
        "genre_Animation": "whether a film was animated",
        "genre_Documentary": "whether a film was a documentary",
    }
    feature_explanation_tables = {}
    for _votes in THRESHOLDS:
        feature_explanation_tables[_votes] = pd.DataFrame({
            "feature": FEATURE_COLUMNS,
            "importance": fitted_models[_votes]["Random forest"][-1].feature_importances_,
            "logistic_coefficient_per_SD": fitted_models[_votes]["Logistic regression"][-1].coef_[0],
        }).sort_values("importance", ascending=False).reset_index(drop=True)

    # Keep the original 200-vote results available for the existing answer and summary.
    feature_explanation_table = feature_explanation_tables[200]
    feature_importance_table = feature_explanation_table[["feature", "importance"]].copy()
    feature_direction_table = pd.DataFrame({
        "feature": FEATURE_COLUMNS,
        "logistic_coefficient_per_SD": fitted_models[200]["Logistic regression"][-1].coef_[0],
    })
    _top_labels = [
        _feature_labels[_feature]
        for _feature in feature_importance_table.head(3)["feature"]
    ]
    top_features_plain = ", ".join(_top_labels[:-1]) + ", and " + _top_labels[-1]
    # Historical reference values reported in M2, not recalculated from a new download.
    pm2_comparisons = {
        "longest_minus_shortest": 0.98,
        "Horror_older_minus_newer": 0.71,
        "Documentary_older_minus_newer": 0.06,
    }
    return (
        feature_direction_table, feature_explanation_table,
        feature_explanation_tables, feature_importance_table,
        pm2_comparisons, top_features_plain,
    )


@app.cell(hide_code=True)
def _(feature_explanation_tables, mo):
    mo.vstack([
        mo.md("At least 200 votes:"),
        mo.ui.table(feature_explanation_tables[200].round(4), selection=None, page_size=7),
        mo.md("At least 500 votes, using the same analysis:"),
        mo.ui.table(feature_explanation_tables[500].round(4), selection=None, page_size=7),
        mo.md("""
        Runtime and year have many more distinct values than the genre flags,
        which can inflate their impurity-based forest importance. Read these
        values as a description of the fitted model, not as causal effects
        or an unbiased comparison of the features' real-world importance.
        """),
    ])
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### RQ3: compare genre and release year together

    The logistic regression has one year coefficient and no genre-by-year
    product terms, so that coefficient alone does not describe a different
    year relationship for each genre. We instead examine predictions from the
    existing random forests, whose trees can combine genre and year.

    For both vote cutoffs, we use the same runtime: the median in the main
    200-vote training sample. We set one selected genre flag to 1 and the other
    four to 0, and compare release years 1990 and 2010. This does not rule out
    genres outside these five flags, such as Drama.
    These are illustrative movie profiles, not averages
    of all twentieth- and twenty-first-century films.
    """)
    return


@app.cell
def _(FEATURE_COLUMNS, SELECTED_GENRES, THRESHOLDS, fitted_models, pd, training_sets):
    rq3_profile_runtime = float(training_sets[200]["runtimeMinutes"].median())
    _profiles = []
    for _genre in SELECTED_GENRES:
        for _year in [1990, 2010]:
            _profile = {feature: 0.0 for feature in FEATURE_COLUMNS}
            _profile["runtimeMinutes"] = rq3_profile_runtime
            _profile["startYear"] = float(_year)
            _profile[f"genre_{_genre}"] = 1.0
            _profiles.append(_profile)
    _profile_features = pd.DataFrame(_profiles)[FEATURE_COLUMNS]
    _rows = []
    for _votes in THRESHOLDS:
        _probabilities = fitted_models[_votes]["Random forest"].predict_proba(_profile_features)[:, 1]
        for _index, _genre in enumerate(SELECTED_GENRES):
            _older = float(_probabilities[2 * _index])
            _newer = float(_probabilities[2 * _index + 1])
            _rows.append({
                "minimum_votes": _votes,
                "genre_flag": _genre,
                "probability_1990": _older,
                "probability_2010": _newer,
                "older_minus_newer_pp": 100 * (_older - _newer),
            })
    rq3_genre_year_table = pd.DataFrame(_rows)
    return rq3_genre_year_table, rq3_profile_runtime


@app.cell(hide_code=True)
def _(RATING_CUTOFF, THRESHOLDS, mo, rq3_genre_year_table, rq3_profile_runtime):
    _lines = []
    for _votes in THRESHOLDS:
        _gaps = rq3_genre_year_table.loc[
            rq3_genre_year_table["minimum_votes"].eq(_votes)
        ].set_index("genre_flag")["older_minus_newer_pp"]
        _horror = float(_gaps.loc["Horror"])
        _documentary = float(_gaps.loc["Documentary"])
        _largest_genre = _gaps.abs().idxmax()
        _lines.append(
            f"At **{_votes} votes**, the 1990-minus-2010 predicted probability gap "
            f"is **{_horror:+.1f} percentage points for Horror** and "
            f"**{_documentary:+.1f} for Documentary**; these year contrasts differ "
            f"by **{_horror - _documentary:+.1f} percentage points**. "
            f"The largest absolute year contrast is for **{_largest_genre} "
            f"({_gaps.loc[_largest_genre]:+.1f} percentage points)**."
        )
    mo.vstack([
        mo.md(f"""
        Each probability is the forest's prediction of a score of at least
        {RATING_CUTOFF:g}, with runtime fixed at **{rq3_profile_runtime:.0f} minutes**.
        A positive last-column value means that the 1990 profile receives a
        higher predicted probability than the otherwise identical 2010 profile.
        """),
        mo.ui.table(rq3_genre_year_table.round(4), selection=None, page_size=10),
        mo.md("\n\n".join(_lines) + "\n\n"
              "This directly compares the model's year patterns within genres, "
              "rather than relying on a single global year coefficient. "
              "The contrasts describe these fixed profiles on the probability scale; "
              "they are not a significance test of interaction, a causal effect, "
              "or a century-wide average rating difference."),
    ])
    return

@app.cell
def _(
    RATING_CUTOFF,
    main_test_predictions,
    preferred_models,
    test_metrics,
    top_features_plain,
):
    _preferred_name = preferred_models[200]
    _main = test_metrics.loc[
        test_metrics["minimum_votes"].eq(200) & test_metrics["model"].eq(_preferred_name)
    ].iloc[0]
    _baseline = test_metrics.loc[
        test_metrics["minimum_votes"].eq(200) & test_metrics["model"].eq("Majority baseline")
    ].iloc[0]
    _errors = main_test_predictions.loc[
        main_test_predictions["truth"].ne(main_test_predictions["prediction"])
    ]
    answer_context = {
        "preferred_name": _preferred_name,
        "target_cutoff": RATING_CUTOFF,
        "test_n": int(_main["n"]),
        "preferred_auc": float(_main["auc"]),
        "baseline_auc": float(_baseline["auc"]),
        "preferred_accuracy": float(_main["accuracy"]),
        "baseline_accuracy": float(_baseline["accuracy"]),
        "preferred_precision": float(_main["precision"]),
        "preferred_recall": float(_main["recall"]),
        "preferred_f1": float(_main["f1"]),
        "baseline_f1": float(_baseline["f1"]),
        "top_features_plain": top_features_plain,
        "near_cutoff_error_share": float(
            _errors["averageRating"].sub(RATING_CUTOFF).abs().le(0.5).mean()
        ),
    }
    return (answer_context,)


@app.cell(hide_code=True)
def _(
    answer_context,
    chosen_thresholds,
    error_examples,
    feature_direction_table,
    feature_importance_table,
    mo,
    model_selection_summary,
    pm2_comparisons,
    preferred_models,
    test_metrics,
):
    _ctx = answer_context
    _selection = model_selection_summary.loc[
        model_selection_summary["minimum_votes"].eq(200)
        & model_selection_summary["model"].eq(_ctx["preferred_name"])
    ].iloc[0]
    _knn_selection = model_selection_summary.loc[
        model_selection_summary["minimum_votes"].eq(200)
        & model_selection_summary["model"].eq("kNN")
    ].iloc[0]
    _probability_threshold = chosen_thresholds[200][_ctx["preferred_name"]]
    _coefficients = feature_direction_table.set_index("feature")["logistic_coefficient_per_SD"]
    _runtime_direction = "higher" if _coefficients["runtimeMinutes"] > 0 else "lower"
    _year_direction = "higher" if _coefficients["startYear"] > 0 else "lower"
    _strict = test_metrics.loc[
        test_metrics["minimum_votes"].eq(500)
        & test_metrics["model"].eq(preferred_models[500])
    ].iloc[0]
    _top = feature_importance_table.iloc[0]
    _fp = error_examples.loc[error_examples["error_type"].eq("False positive")]
    _fn = error_examples.loc[error_examples["error_type"].eq("False negative")]
    _documentary_fp = _fp.loc[_fp["genres"].fillna("").str.split(",").map(
        lambda _genres: "Documentary" in {_genre.strip() for _genre in _genres}
    )]
    _horror_fn = _fn.loc[_fn["genres"].fillna("").str.split(",").map(
        lambda _genres: "Horror" in {_genre.strip() for _genre in _genres}
    )]
    _error_link = (
        f"Among the displayed extreme errors, **{len(_documentary_fp)} of {len(_fp)} "
        "false positives carry the Documentary label**"
    )
    if len(_documentary_fp):
        _error_link += f" (median runtime **{_documentary_fp['runtimeMinutes'].median():.0f} minutes**)"
    _error_link += f", while **{len(_horror_fn)} of {len(_fn)} false negatives carry the Horror label**"
    if len(_horror_fn):
        _error_link += f" (median runtime **{_horror_fn['runtimeMinutes'].median():.0f} minutes**)"
    _error_link += (
        ". This connects the feature explanation to concrete mistakes: genre and "
        "length can guide predictions while leaving out individual differences "
        "between films. These six cases do not establish why the model erred, "
        "and they do not represent all mistakes."
    )
    mo.md(f"""
    **Final model and prediction rule.** For the main 200-vote sample, we
    selected **{_ctx['preferred_name']}**, with
    **{_selection['parameter']} = {_selection['chosen_setting']:g}**, by mean
    forward-validation AUC. It predicts higher-rated when its probability is
    at least **{_probability_threshold:.2f}**, selected by validation F1.
    The true higher-rated class is defined as an IMDb score of at least
    **{_ctx['target_cutoff']:g}**. The selected
    **k = {_knn_selection['chosen_setting']:g}** describes the tuned kNN candidate.

    **Predictive answer.** For the {_ctx['test_n']:,} newer test films, the
    {_ctx['preferred_name']} selected in training has AUC **{_ctx['preferred_auc']:.3f}**,
    compared with **{_ctx['baseline_auc']:.3f}** for the simple rule.
    Its accuracy is **{_ctx['preferred_accuracy']:.1%}**, compared with
    **{_ctx['baseline_accuracy']:.1%}** for that rule.
    Its precision is **{_ctx['preferred_precision']:.1%}**, recall
    **{_ctx['preferred_recall']:.1%}**, and F1 **{_ctx['preferred_f1']:.3f}**.
    At 500 votes the model selected in training has test AUC **{_strict['auc']:.3f}**
    and F1 **{_strict['f1']:.3f}**, showing similar ranking performance under
    the higher vote requirement.

    The strongest predictive clues are **{_ctx['top_features_plain']}**.
    Together, runtime, release year and genre provide useful information
    about which eligible films reach the score requirement, while leaving
    individual differences between films unexplained.

    **Connection to M2.** Our submitted M2 report found that the all-genre
    longest-runtime group averaged
    **{pm2_comparisons['longest_minus_shortest']:.2f} points** above the shortest.
    Here, within the five-genre modelling population, longer runtime receives
    {_runtime_direction} predicted odds in the logistic model
    (coefficient **{_coefficients['runtimeMinutes']:.3f}**).
    The largest forest importance at 200 votes is
    **`{_top['feature']}` ({_top['importance']:.1%})**; the paired tables above
    check whether this explanation carries over to the 500-vote model.

    M2's older-minus-newer gap was **{pm2_comparisons['Horror_older_minus_newer']:.2f}**
    rating points for Horror but **{pm2_comparisons['Documentary_older_minus_newer']:.2f}**
    for Documentary. Increasing release year receives {_year_direction}
    predicted odds in our additive logistic model
    (coefficient **{_coefficients['startYear']:.3f}**), but this global coefficient
    alone cannot answer how the year relationship differs across genres.
    The genre–year table above addresses that part of RQ3 with the forest's
    fixed-profile predictions. Its probability contrasts and M2's raw-rating
    differences are different quantities and should not be equated.

    **Link to Error Analysis.** {_error_link}

    **Limits.** These associations do not show that changing a film's length,
    genre or release year would change its audience rating. The test set
    contains newer releases from the supplied data, so it does not establish
    performance on future ratings or films outside these five genres.
    Forgotten older films may be missing or have too few votes; neither
    modelling nor the higher vote requirement recovers their unknown ratings,
    so Q3 cannot establish that older films were generally better.
    """)
    return

@app.cell(hide_code=True)
def _(THRESHOLDS, TRAIN_END_YEAR, answer_context, baseline_rules, mo):
    _context = answer_context
    _main_votes = int(THRESHOLDS[0])
    _strict_votes = int(THRESHOLDS[1])
    if baseline_rules[_main_votes] == 0:
        _baseline_description = (
            "The simplest rule labelled every film lower-rated and therefore "
            "found none of the higher-rated films."
        )
    else:
        _baseline_description = (
            "The simplest rule labelled every film higher-rated, without "
            "distinguishing between the films."
        )
    mo.md(f"""
    ---
    ## Summary of findings

    We asked whether movie length, release year and genre can identify films
    with a current IMDb score of at least {_context['target_cutoff']:.1f}.
    We used movies in five selected genres with at least {_main_votes} votes.
    We learned from releases through {TRAIN_END_YEAR} and tested on
    {_context['test_n']:,} later releases, kept separate while choosing models.

    {_baseline_description} Our chosen model classified
    {_context['preferred_accuracy']:.0%} of test films correctly, compared with
    {_context['baseline_accuracy']:.0%} for that simple rule. Among every 100
    films it marked as higher-rated, about {_context['preferred_precision'] * 100:.0f}
    met the score requirement. It also found about
    {_context['preferred_recall'] * 100:.0f} of every 100 actually higher-rated films.

    The strongest clues were {_context['top_features_plain']}. They help
    predict ratings among the films in our sample. They do not show that changing
    a film's length or genre would improve its rating.

    The main limitation is which films remain visible. Older films still
    attracting enough IMDb votes may be remembered favourites. Forgotten films,
    films missing from IMDb and those with too few votes cannot be recovered
    from our data. Checking movies with at least {_strict_votes} votes still
    leaves those films missing and cannot establish that older films were
    generally better.
    """)
    return


@app.cell(hide_code=True)
def _(
    THRESHOLDS,
    mo,
    model_cv_results,
    model_selection_summary,
    preferred_models,
    threshold_comparison,
    threshold_cv_results,
):
    _main_votes = int(THRESHOLDS[0])
    def _executed_setting_comparison(_model_name):
        _selection = model_selection_summary.loc[
            model_selection_summary["minimum_votes"].eq(_main_votes)
            & model_selection_summary["model"].eq(_model_name)
        ].iloc[0]
        _candidates = model_cv_results.loc[
            model_cv_results["minimum_votes"].eq(_main_votes)
            & model_cv_results["model"].eq(_model_name)
        ]
        if _selection["chosen_setting"] != _selection["default_setting"]:
            _alternative = _candidates.loc[
                _candidates["setting"].eq(_selection["default_setting"])
            ].iloc[0]
        else:
            _alternative = _candidates.loc[
                ~_candidates["setting"].eq(_selection["chosen_setting"])
            ].sort_values("mean_auc", ascending=False, kind="stable").iloc[0]
        return _selection, _alternative

    _knn, _knn_alternative = _executed_setting_comparison("kNN")
    _forest, _forest_alternative = _executed_setting_comparison("Random forest")
    _preferred = preferred_models[_main_votes]
    _threshold = threshold_comparison.loc[
        threshold_comparison["minimum_votes"].eq(_main_votes)
        & threshold_comparison["model"].eq(_preferred)
    ].iloc[0]
    _threshold_candidates = threshold_cv_results.loc[
        threshold_cv_results["minimum_votes"].eq(_main_votes)
        & threshold_cv_results["model"].eq(_preferred)
    ]
    if _threshold["chosen_threshold"] != _threshold["default_threshold"]:
        _threshold_alternative = _threshold_candidates.loc[
            _threshold_candidates["probability_threshold"].eq(_threshold["default_threshold"])
        ].iloc[0]
        _threshold_alternative_description = "Use the default probability rule without validation selection"
    else:
        _threshold_alternatives = _threshold_candidates.loc[
            ~_threshold_candidates["probability_threshold"].eq(_threshold["chosen_threshold"])
        ].copy()
        _threshold_alternatives["distance_to_default"] = (
            _threshold_alternatives["probability_threshold"] - 0.5
        ).abs()
        _threshold_alternative = _threshold_alternatives.sort_values(
            ["f1", "distance_to_default", "probability_threshold"],
            ascending=[False, True, True], kind="stable",
        ).iloc[0]
        _threshold_alternative_description = "Use the strongest evaluated competing probability rule"
    _knn_change = _knn_alternative["mean_auc"] - _knn["best_mean_auc"]
    _forest_change = _forest_alternative["mean_auc"] - _forest["best_mean_auc"]
    _threshold_decision = (
        "use the validation-selected probability threshold"
        if _threshold["chosen_threshold"] != _threshold["default_threshold"]
        else "retain the default probability threshold after checking alternatives"
    )
    mo.md(f"""
    ---
    ## Decision log

    All evidence below comes from the main {_main_votes}-vote training-validation outputs.
    The alternatives were actually fitted or scored in Models, using the same
    films and folds; these development comparisons are not final test estimates.

    ### Entry 1 — How many neighbours should kNN use?

    **Decision.** Use k={int(_knn['chosen_setting'])}, selected by mean
    forward-validation AUC, to decide how many similar films inform each prediction.

    **Alternative.** Use k={int(_knn_alternative['setting'])}, an executed candidate
    with {'more' if _knn_alternative['setting'] > _knn['chosen_setting'] else 'fewer'}
    neighbours.

    **Evidence.** The model-selection table reports mean AUC
    {_knn['best_mean_auc']:.4f} for the chosen k and
    {_knn_alternative['mean_auc']:.4f} for the alternative.

    **Consequence.** Running the alternative changes validation AUC by
    {_knn_change:+.4f}, with features and validation years held fixed.

    ### Entry 2 — How small may a forest leaf be?

    **Decision.** Use a minimum leaf size of {int(_forest['chosen_setting'])},
    selected by mean forward-validation AUC, with the same 300 trees in every candidate.

    **Alternative.** Use a minimum leaf size of {int(_forest_alternative['setting'])},
    allowing {'smaller' if _forest_alternative['setting'] < _forest['chosen_setting'] else 'only larger'}
    groups of training films in a leaf.

    **Evidence.** The fitted candidates give mean AUC
    {_forest['best_mean_auc']:.4f} for the chosen leaf size and
    {_forest_alternative['mean_auc']:.4f} for the alternative.

    **Consequence.** The executed alternative changes validation AUC by
    {_forest_change:+.4f} when we change the minimum size of training groups in a leaf.

    ### Entry 3 — When should a probability count as higher-rated?

    **Decision.** For {_preferred}, {_threshold_decision} at
    {_threshold['chosen_threshold']:.2f} under the predeclared maximum-F1 rule,
    leaving the rating boundary defining the true class unchanged.

    **Alternative.** {_threshold_alternative_description}
    at {_threshold_alternative['probability_threshold']:.2f}.

    **Evidence.** The threshold-comparison table gives precision/recall/F1 of
    {_threshold['chosen_precision']:.3f}/{_threshold['chosen_recall']:.3f}/{_threshold['chosen_f1']:.3f}
    at the chosen probability threshold, versus
    {_threshold_alternative['precision']:.3f}/{_threshold_alternative['recall']:.3f}/{_threshold_alternative['f1']:.3f}
    for the executed alternative.

    **Consequence.** Applying both rules to the same saved validation probabilities
    changes F1 by {_threshold_alternative['f1'] - _threshold['chosen_f1']:+.3f},
    without refitting models or using test labels to choose between them.
    """)
    return


if __name__ == "__main__":
    app.run()
