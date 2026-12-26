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
| [Basic ML and ensembles](basic_ml.ipynb) | Stacking logistic regression, SVM and decision trees; random forest |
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
pip install jupyter numpy pandas matplotlib seaborn scikit-learn scipy xgboost joblib nltk tensorflow keras
```

Open the notebooks in Jupyter or upload them to Google Colab. The Iris and Titanic notebooks that use `seaborn.load_dataset()` may need internet access on the first run.

### Datasets

Some notebooks load local datasets that are not included in this repository. Obtain the appropriate dataset separately and place it in the notebook's working directory using the expected filename.

| Notebook | Expected file(s) |
| --- | --- |
| Insurance EDA | `insurance.csv` |
| Anime feature extraction | `anime.csv` |
| Heart disease prediction | `heart.csv` |
| NLP emotion classification | `train.txt` (semicolon-separated text and emotion labels) |
| Iris ANN | `Iris.csv` |
| MNIST CNN | `mnist_train.csv`, `mnist_test.csv` |

## What's next

This is an ongoing learning repository. Some notebooks are still work in progress and may require small corrections before running end to end. My next steps are to improve reproducibility, keep training and test data separate during preprocessing and validation, and explore more deep learning architectures through practical projects.

I plan to keep adding my experiments as I learn more about machine learning, deep learning and generative AI.
