
# Notebooks – Tiny Transformer Implementation

This folder contains the Python implementation files used to develop, train, evaluate, and run the Tiny Transformer Language Model.

## Files and Their Purpose

| File | Description |
|---|---|
| `app.py` | Runs the Gradio interactive interface. |
| `model.py` | Defines the Transformer model architecture. |
| `train.py` | Trains the language model. |
| `evaluate_model.py` | Evaluates model performance. |
| `generate_text.py` | Generates text using the trained model. |
| `load_dataset.py` | Loads the TinyStories dataset. |
| `preprocess.py` | Preprocesses text data. |
| `prepare_training_data.py` | Prepares training and validation data. |
| `initialize_model.py` | Initializes the model. |
| `plot_training.py` | Generates training performance graphs. |
| `requirements.txt` | Lists required Python libraries. |
| `trained_model.pth` | Stores the trained model parameters. |
| `training_data.pt` | Stores prepared training data. |

## Running the Application

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Run the Gradio Application

```bash
python app.py
```

Open the local URL displayed in the terminal to access the interactive interface.
