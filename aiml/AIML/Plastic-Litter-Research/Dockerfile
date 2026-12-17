
# Start with the TensorFlow image
FROM tensorflow/tensorfloexit
w:2.22.0

# Prevent Python from writing .pyc files
ENV PYTHONDONTWRITEBYTECODE=1

# Show Python output immediately
ENV PYTHONUNBUFFERED=1

# Install the Graphviz system application
RUN apt-get update && apt-get install -y --no-install-recommends \
    graphviz \
    && rm -rf /var/lib/apt/lists/*

# Install Python dependencies
RUN python -m pip install --no-cache-dir \
    Pillow \
    requests \
    jupyter \
    numpy \
    pandas \
    matplotlib \
    seaborn \
    graphviz \
    Cython \
    pycocotools \
    scipy \
    scikit-image \ 
    random

# Default project directory
WORKDIR /workspace

# Start the container with Bash
CMD ["bash"]

COPY docker-entrypoint.sh /usr/local/bin/docker-entrypoint.sh

RUN chmod +x /usr/local/bin/docker-entrypoint.sh

ENTRYPOINT ["/usr/local/bin/docker-entrypoint.sh"]

CMD ["bash"]