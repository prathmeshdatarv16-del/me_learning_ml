# Me Learning ML

This repository is a record of my machine learning and deep learning journey. I started with understanding datasets, preprocessing and classical machine learning algorithms, and gradually moved towards neural networks and computer vision.

Most of these notebooks are practice experiments. I use them to understand how algorithms work, compare different approaches and learn from mistakes rather than simply chase the highest accuracy.

## Notebooks

| Notebook | What I explored |
| --- | --- |
| [EDA on insurance data](eda_on_insurance.ipynb) | Exploratory data analysis, missing values, outliers, encoding, feature engineering, correlation, chi-square tests and linear regression |
| [Feature extraction on anime data](feature_extraction_anime_data.ipynb) | Extracting structured information such as episode counts and dates from text |
| [Titanic classification](titanic_for_logistic_regrression.ipynb) | Logistic regression, KNN, Naive Bayes, decision trees, SVM, confusion matrices and cross-validation |
| [Heart disease prediction](heart_prediction.ipynb) | Data cleaning, handling invalid values, encoding, scaling, comparing classifiers and saving models |
| [Basic ML and ensembles](basic_ml.ipynb) | Stacking logistic regression, SVM and decision trees; random forest, AdaBoost, gradient boosting and XGBoost |
| [Hyperparameter tuning on Iris](iris_grid_srch_cv.ipynb) | SVM, GridSearchCV and RandomizedSearchCV |
| [NLP on emotion data](nlp_emotions_dataset.ipynb) | Text cleaning, bag of words, TF-IDF, Multinomial Naive Bayes and logistic regression |
| [Artificial neural network](ANN_pjt.ipynb) | Iris classification using a perceptron and a multi-layer ANN, activation functions and training curves |
| [Convolutional neural network](CNN.ipynb) | MNIST digit classification, image preprocessing, convolutions, pooling, dropout and comparison with a perceptron and ANN |

## Applying what I learned: SupplyChainAI

After working through these concepts, I built [**SupplyChainAI**](https://github.com/prathmeshdatarv16-del/SupplyChainAI), a project for predicting late delivery risk using the DataCo Supply Chain dataset.

Working with over 180,000 records was a different challenge from the smaller practice datasets. I applied exploratory data analysis, preprocessing pipelines, feature engineering, model comparison and hyperparameter tuning. I also experimented with a neural network and learned why preventing data leakage and using a realistic chronological split are important.

One of my biggest takeaways was that a more complicated model does not necessarily produce a better result. Understanding the data, selecting useful features and evaluating models honestly can matter more than increasing model complexity.

The full project, results and limitations are available in the [SupplyChainAI repository](https://github.com/prathmeshdatarv16-del/SupplyChainAI).

## Tools and libraries

- Python and Jupyter Notebook / Google Colab
- NumPy, pandas, matplotlib and seaborn
- scikit-learn, SciPy, XGBoost and joblib
- NLTK for text processing
- TensorFlow and Keras for deep learning

## Running the notebooks

Clone the repository:

```bash
git clone https://github.com/prathmeshdatarv16-del/me_learning_ml.git
cd me_learning_ml
```

Install the libraries used across the notebooks:

```bash
pip install -r requirements.txt
```

Use Python 3.11 or 3.12 for the widest TensorFlow compatibility. Open the notebooks in Jupyter or Google Colab from the repository root. Titanic uses seaborn's online dataset on the first run.

### Datasets

Most local datasets are included, with sources documented in [DATASETS.md](DATASETS.md). MNIST is downloaded by Keras when the original CSVs are absent, rather than committing a roughly 110 MB training file.

| Notebook | Expected file(s) |
| --- | --- |
| Insurance EDA | `insurance.csv` (included) |
| Anime feature extraction | `anime.csv` (included) |
| Heart disease prediction | `heart.csv` (included) |
| NLP emotion classification | `train.txt`, or the included compressed dataset parts (automatically reconstructed) |
| Iris ANN and classical ML | `Iris.csv` (included) |
| MNIST CNN | Original CSVs if available; otherwise the standard Keras MNIST download |

## What's next

This is an ongoing learning repository. The notebooks are experiments, not production systems. I have corrected preprocessing and validation leakage in several exercises and added a separate validation split for ANN and CNN experiments. My next steps are to explore more deep learning architectures and improve evaluation through practical projects.

I plan to keep adding my experiments as I learn more about machine learning, deep learning and generative AI.
