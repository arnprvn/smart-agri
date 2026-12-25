from pathlib import Path
import json
import tensorflow as tf

ROOT = Path(__file__).resolve().parents[3]
DATA = ROOT / "datasets" / "plant_disease"
OUT = ROOT / "trained_models"
IMG_SIZE = (224, 224)
BATCH = 32

def main():
    train_dir, val_dir = DATA / "train", DATA / "validation"
    if not train_dir.exists() or not val_dir.exists():
        raise SystemExit("Expected datasets/plant_disease/train and validation folders. See README.")
    train = tf.keras.utils.image_dataset_from_directory(train_dir, image_size=IMG_SIZE, batch_size=BATCH)
    val = tf.keras.utils.image_dataset_from_directory(val_dir, image_size=IMG_SIZE, batch_size=BATCH, shuffle=False)
    classes = train.class_names
    base = tf.keras.applications.MobileNetV2(input_shape=(*IMG_SIZE, 3), include_top=False, weights="imagenet")
    base.trainable = False
    inputs = tf.keras.Input(shape=(*IMG_SIZE, 3))
    x = tf.keras.applications.mobilenet_v2.preprocess_input(inputs)
    x = base(x, training=False)
    x = tf.keras.layers.GlobalAveragePooling2D()(x)
    x = tf.keras.layers.Dropout(0.2)(x)
    outputs = tf.keras.layers.Dense(len(classes), activation="softmax")(x)
    model = tf.keras.Model(inputs, outputs)
    model.compile(optimizer="adam", loss="sparse_categorical_crossentropy", metrics=["accuracy"])
    model.fit(train, validation_data=val, epochs=8)
    OUT.mkdir(parents=True, exist_ok=True)
    model.save(OUT / "plant_disease.keras")
    (OUT / "plant_disease_classes.json").write_text(json.dumps(classes), encoding="utf-8")
    print("Saved disease model and class names.")

if __name__ == "__main__":
    main()
