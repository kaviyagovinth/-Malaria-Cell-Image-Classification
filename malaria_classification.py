
import tensorflow as tf
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

# Load the already trained model
model = tf.keras.models.load_model("malaria_model.keras")

IMAGE_SIZE = (150, 150)
dataset_path = Path("cell_images")


def predict_image(image_path):
    image = tf.keras.utils.load_img(
        image_path,
        target_size=IMAGE_SIZE
    )

    image_array = tf.keras.utils.img_to_array(image)
    image_array = image_array / 255.0
    image_array = np.expand_dims(image_array, axis=0)

    probability = float(model.predict(image_array, verbose=0)[0][0])

    if probability >= 0.5:
        result = "Uninfected"
        confidence = probability * 100
    else:
        result = "Parasitized"
        confidence = (1 - probability) * 100

    print("\nImage:", image_path.name)
    print("Predicted class:", result)
    print(f"Confidence: {confidence:.2f}%")

    plt.imshow(image)
    plt.title("Prediction: " + result)
    plt.axis("off")
    plt.show()


# Find one image from each category
parasitized_images = list((dataset_path / "Parasitized").glob("*.png"))
uninfected_images = list((dataset_path / "Uninfected").glob("*.png"))

if not parasitized_images or not uninfected_images:
    raise FileNotFoundError("Dataset images not found.")

predict_image(parasitized_images[0])
predict_image(uninfected_images[0])
