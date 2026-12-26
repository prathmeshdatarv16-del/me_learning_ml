"""Export canonical MNIST to the CSV format used in CNN.ipynb."""
from pathlib import Path

import pandas as pd
from tensorflow.keras.datasets import mnist


def main():
    train, test = mnist.load_data()
    columns = [f"{row}x{col}" for row in range(1, 29) for col in range(1, 29)]
    for name, (images, labels) in (("train", train), ("test", test)):
        path = Path(f"mnist_{name}.csv")
        if path.exists():
            print(f"Skipping existing {path}")
            continue
        frame = pd.DataFrame(images.reshape(-1, 784), columns=columns)
        frame.insert(0, "label", labels)
        frame.to_csv(path, index=False)
        print(f"Saved {path}: {len(frame)} rows")


if __name__ == "__main__":
    main()
