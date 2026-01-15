FROM ccr.ccs.tencentyun.com/library/ubuntu:latest

# 安装必要的软件包
RUN apt-get update && apt-get install -y \
    wget \
    bzip2 \
    ca-certificates \
    libglib2.0-0 \
    libxext6 \
    libsm6 \
    libxrender1 \
    git \
    mercurial \
    subversion

# 下载并安装Miniconda
RUN wget https://repo.anaconda.com/miniconda/Miniconda3-latest-Linux-x86_64.sh -O ~/miniconda.sh && \
    /bin/bash ~/miniconda.sh -b -p /opt/conda && \
    rm ~/miniconda.sh

# 添加conda到环境变量
ENV PATH /opt/conda/bin:$PATH

# 创建一个新的conda环境并安装项目所需的包
COPY environment.yml /environment.yml
RUN conda env create -f /environment.yml

RUN conda activate myenv
# 激活conda环境
SHELL ["conda", "run", "-n", "myenv", "/bin/bash", "-c"]

# 设置工作目录
WORKDIR /app
# 复制项目文件到容器中
COPY . /app

RUN pip install -r /app/requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple

# 运行项目
CMD ["conda", "run", "-n", "myenv", "python", "./main.py"]

