# **PURPOSE**

#### this project is made to recognize whether you draw

- a circle
- a square
- a triangle

# **RUN**

#### launch the drawing window from the project folder

```bash
python3 run.py
```

on Windows use `py run.py`. you need Python 3.10 or later with `venv` and Tk support. to check Tk, run `python3 -m tkinter` on macOS or Linux, or `py -m tkinter` on Windows. a small window should open. if it fails, install the Tk component for your Python distribution. [Python's Tkinter guide](https://docs.python.org/3/library/tkinter.html)

the launcher uses your active virtual environment or creates `.venv` in the project folder. the environment it creates can use system packages, including Tk. it installs any missing PyTorch and Pillow requirements, then opens the app with the bundled model. the first download needs internet. later launches reuse the installed packages.

# **HOW IT WORKS**

```mermaid
flowchart TD
    Start["run.py"] -->|Install missing packages| App["Open drawing canvas"]
    Samples["Labeled PNGs"] -->|Optional training with train.py| Weights["shape_model.pt"]
    Weights -->|Load weights| App
    App --> Ink{"Ink after an edit?"}
    Ink -->|No| Zero["Show 0% for each shape"]
    Ink -->|Yes| Prep["Prepare 64 × 64 input"]
    Prep --> CNN["Run CNN on CPU"]
    CNN --> Scores["Show three softmax percentages"]
```

the app inverts grayscale values, crops to the ink and resizes it to fit a 56 × 56 area. it centers the result on a 64 × 64 grid, preserving the proportions of the drawing.

while you draw or erase, the app schedules a prediction with a 50 ms delay. releasing the pointer or clearing the canvas updates the scores immediately. for a drawing with ink, the triangle, square and circle percentages add up to 100%.

# **MODEL**

#### the convolutional neural network (CNN) has 13,859 neurons and 17,371 trainable parameters

for one 64 × 64 drawing, the neuron count includes each output of a convolutional or linear layer once. each convolution row also includes the trainable scale and bias of its batch normalization layer in the parameter count.

| layer | output shape | neurons | trainable parameters |
| --- | --- | ---: | ---: |
| convolution 1 | 8 × 32 × 32 | 8,192 | 224 |
| convolution 2 | 16 × 16 × 16 | 4,096 | 1,200 |
| convolution 3 | 24 × 8 × 8 | 1,536 | 3,528 |
| hidden linear layer | 32 | 32 | 12,320 |
| output linear layer | 3 | 3 | 99 |
| **total** | | **13,859** | **17,371** |

[download the project infographic (PNG)](docs/shape-finder.png)

# **TRAINING**

#### retrain the model with your own drawings

the trained weights are included. to retrain, put labeled PNGs in `samples/` with names such as `circle1.png`, `square1.png` and `triangle1.png`. after the first launch, run the training script in the same environment as the app. with the default `.venv` on macOS or Linux, use

```bash
.venv/bin/python train.py
```

on Windows use `.\.venv\Scripts\python.exe train.py`. if your virtual environment is already active, use `python train.py`. training runs on the CPU and replaces `shape_model.pt` with the newly learned weights.

*this is my first achievable project ever so spread no hate and i hope you have fun testing it out! :)*

