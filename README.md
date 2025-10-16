# YOLOv8 Object Detection API using FastAPI

A lightweight API that accepts an image via the `/detect` endpoint and returns a JSON response containing class names, confidence scores, and bounding box coordinates.

**Important:** This project has two main functionalities:
1.  Running a FastAPI server to get object detection results for an uploaded image via an API call.
2.  Running inference directly on local images using the YOLOv8 model, which saves the resulting images with bounding boxes.

Output images with bounding boxes are **only** generated when running local inference (see Step 4), not when calling the API. The API returns JSON data only.

## Getting Started

Follow these instructions to set up and run the project on your local machine.

### Prerequisites

- Python 3.8+

### Installation and Usage

1.  **Clone or download the project.**
    ```bash
    git clone <repository-url>
    cd <repository-directory>
    ```

2.  **Create and activate a Python virtual environment.**

    *   **On Windows:**
        ```bash
        python -m venv venv
        .\venv\Scripts\activate
        ```

    *   **On macOS/Linux:**
        ```bash
        python3 -m venv venv
        source venv/bin/activate
        ```

3.  **Install the required dependencies.**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Run inference on local images to generate output images.**

    This step will process a local image and save a new image with bounding boxes in the `runs/detect/predict/` directory. This is the only step that generates image files.

    ```bash
    yolo detect predict model=yolov8n.pt source=images/bus.jpg
    ```
    You can replace `images/bus.jpg` with the path to any other image in the `images` folder.

5.  **Run the FastAPI application.**
    ```bash
    uvicorn app:app --reload
    ```
    The application will be running and accessible at `http://127.0.0.1:8000`.

6.  **Test the API via Swagger UI.**

    *   Open your browser and go to `http://127.0.0.1:8000/docs`.
    *   Click on the `/detect` endpoint, then click "Try it out".
    *   Upload an image file and click "Execute".
    *   The API will return a JSON response with the detection results. No image file will be saved from this action.

7.  **Check the saved output images.**

    After running the local inference command from Step 4, you can find the output images in the `runs/detect/predict/` directory. This folder is created automatically upon first inference.

8.  **Deactivate the virtual environment.**

    When you are finished, deactivate the virtual environment:
    ```bash
    deactivate
    ```
