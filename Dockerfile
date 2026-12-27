FROM pytorch/pytorch:2.3.1-cuda12.1-cudnn8-devel
WORKDIR /workspace/VGGT-Bridge
COPY . .
RUN pip install -r requirements.txt && python setup.py install
