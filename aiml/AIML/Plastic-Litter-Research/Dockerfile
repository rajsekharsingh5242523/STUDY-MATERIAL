
# TensorFlow 2.22 with GPU and Jupyter
FROM tensorflow/tensorflow:2.22.0-gpu-jupyter

# Python environment
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Install Graphviz system application
RUN apt-get update && apt-get install -y --no-install-recommends \
    graphviz \
    && rm -rf /var/lib/apt/lists/*

# Install project dependencies
RUN python -m pip install --no-cache-dir \
    Pillow \
    requests \
    numpy \
    pandas \
    matplotlib \
    seaborn \
    graphviz \
    Cython \
    pycocotools \
    scipy \
    imgaug \
    imageio \
    scikit-image \
    jupyterlab \
    libgl1 \
    libglib2.0-0 \
    imaug==0.4.2 \

# Project directory
WORKDIR /workspace

# Start Jupyter Notebook
EXPOSE 8888

CMD ["jupyter", "notebook", "--ip=0.0.0.0", "--port=8888", "--no-browser", "--allow-root"]
