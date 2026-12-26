# Dataset sources

These are educational datasets used in the corresponding notebooks. The repository does not claim ownership of the underlying data. Do not use the health-related notebooks for clinical or insurance decisions.

| File | Source / attribution |
| --- | --- |
| Iris.csv | R. A. Fisher, Iris (1936), UCI Machine Learning Repository, [DOI 10.24432/C56C76](https://doi.org/10.24432/C56C76), CC BY 4.0. Local CSV has an ID column and renamed headings. |
| heart.csv | [Fedesoriano, Heart Failure Prediction Dataset](https://www.kaggle.com/datasets/fedesoriano/heart-failure-prediction), 918 rows, combined public educational data; ODbL 1.0 attribution: [license](https://opendatacommons.org/licenses/odbl/1-0/). |
| insurance.csv | [Insurance Premium Prediction](https://www.kaggle.com/datasets/noordeen/insurance-premium-prediction), the 1,338-row, expenses-column educational variant of the data used in Brett Lantz's Machine Learning with R. |
| anime.csv | Small local anime ranking sample (title, rank, score and display metadata); underlying listing metadata from MyAnimeList. |
| data/emotions/train.txt.gz.part* | [Praveen Govi, Emotions dataset for NLP](https://www.kaggle.com/datasets/praveengovi/emotions-dataset-for-nlp), CC BY-SA 4.0, [license](https://creativecommons.org/licenses/by-sa/4.0/). The original train.txt is losslessly gzip-compressed and split into eight parts for transfer; the notebook reassembles and verifies it. |
| MNIST | Yann LeCun, Corinna Cortes and Christopher J. C. Burges, [MNIST](https://www.tensorflow.org/datasets/catalog/mnist), standard 60,000 training and 10,000 test images. Loaded via Keras; optional CSV export below. |
| Titanic | Seaborn example dataset, loaded with `seaborn.load_dataset('titanic')`. |

## MNIST CSV export

The original CSVs exceed practical repository upload sizes (training: about 110 MB, test: about 18 MB). The CNN notebook automatically downloads canonical MNIST from Keras when the files are absent; no manual setup is required beyond internet access.

To generate local CSVs in the expected format:

```bash
python prepare_mnist.py
```

The export does not overwrite existing files. The CSVs and trained model artifacts are ignored by Git.
