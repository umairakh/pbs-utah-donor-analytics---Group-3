import numpy as np
import pandas as pd
from sklearn.ensemble import HistGradientBoostingRegressor, HistGradientBoostingClassifier
from sklearn.impute import SimpleImputer

DATA = "individual_modeling/outputs/regression_modeling_dataset.csv"
OUTPUT = "individual_modeling/outputs/major_donor_upgrade_validation.csv"

FEATURES = [
    "prior_year_total",
    "prior_2_year_total",
    "prior_3_year_total",
    "prior_year_gift_count",
    "prior_2_year_gift_count",
    "prior_3_year_gift_count",
    "days_since_last_donation",
    "historical_giving_trend",
]

df = pd.read_csv(DATA, low_memory=False)
results = []

for fy in [2024, 2025]:
    train = df[df.prediction_fy < fy].copy()
    valid = df[df.prediction_fy == fy].copy()

    imputer = SimpleImputer(strategy="median")
    X_train = imputer.fit_transform(train[FEATURES])
    X_valid = imputer.transform(valid[FEATURES])
    y_train = train.target_total.to_numpy()

    direct = HistGradientBoostingRegressor(
        random_state=42, max_depth=6,
        learning_rate=0.05, max_iter=300,
        min_samples_leaf=20
    )
    direct.fit(X_train, y_train)
    valid["direct_hgb"] = direct.predict(X_valid)

    classifier = HistGradientBoostingClassifier(
        random_state=42, max_depth=6,
        learning_rate=0.05, max_iter=300,
        min_samples_leaf=20
    )
    classifier.fit(X_train, (y_train > 0).astype(int))

    positive = y_train > 0
    amount_model = HistGradientBoostingRegressor(
        random_state=42, max_depth=6,
        learning_rate=0.05, max_iter=300,
        min_samples_leaf=20
    )
    amount_model.fit(X_train[positive], y_train[positive])

    valid["two_stage"] = (
        classifier.predict_proba(X_valid)[:, 1]
        * amount_model.predict(X_valid)
    )
    valid["prior_year"] = valid.prior_year_total

    prospects = valid[valid.prior_year_total < 1000].copy()
    prospects["upgraded"] = prospects.target_total >= 1000

    total_upgrades = int(prospects.upgraded.sum())
    base_rate = prospects.upgraded.mean()

    for model in ["prior_year", "direct_hgb", "two_stage"]:
        ranked = prospects.sort_values(
            [model, "constituent_id"],
            ascending=[False, True]
        )

        for k in [100, 500]:
            selected = ranked.head(k)
            identified = int(selected.upgraded.sum())
            precision = identified / len(selected)
            recall = identified / total_upgrades if total_upgrades else 0
            lift = precision / base_rate if base_rate else 0

            results.append({
                "fy": fy,
                "model": model,
                "top_k": k,
                "identified_upgrades": identified,
                "total_upgrades": total_upgrades,
                "precision": precision,
                "recall": recall,
                "lift": lift,
                "actual_giving_captured": selected.target_total.sum(),
            })

result = pd.DataFrame(results)
result.to_csv(OUTPUT, index=False)
print(result.to_string(index=False))
print(f"\nRESULTS_PATH={OUTPUT}")
