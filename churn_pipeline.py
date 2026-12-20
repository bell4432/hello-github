from sklearn.pipeline import make_pipeline; from sklearn.ensemble import RandomForestClassifier; pipe = make_pipeline(RandomForestClassifier()).fit(X, y)
