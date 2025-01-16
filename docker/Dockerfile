FROM registry.openanolis.cn/openanolis/nginx:1.14.1-8.6

RUN dnf -y install mesa-libGL make gcc sqlite-devel openssl-devel bzip2-devel libffi-devel zlib-devel xz-devel wget pkg-config \
    && cd / \
    && wget https://www.python.org/ftp/python/3.7.13/Python-3.7.13.tgz \
    && tar xzf Python-3.7.13.tgz \
    && cd Python-3.7.13/ \
    && ./configure --enable-shared --enable-loadable-sqlite-extensions \
    && make -j 8 \
    && make install \
    && echo /usr/local/lib > /etc/ld.so.conf.d/python37.conf \
    && ldconfig \
    && wget https://bootstrap.pypa.io/pip/3.7/get-pip.py \
    && python3.7 get-pip.py \
    && python3.7 -m pip install paddlepaddle paddleocr fastapi pydantic uvicorn gunicorn cython -i https://mirrors.westlake.edu.cn/pypi/simple \
    && cd .. \
    && rm -rf Python-3.7.13 \
    && rm -rf Python-3.7.13.tgz \
    && mkdir /enlightenment_teaching \
    && python3.7 <<EOF
from paddleocr import PaddleOCR
ocr_en = PaddleOCR(lang='en')
ocr_ch = PaddleOCR(lang='ch')
EOF

COPY ocr.cpython-37m-x86_64-linux-gnu.so /enlightenment_teaching/ocr.cpython-37m-x86_64-linux-gnu.so
COPY start.sh /enlightenment_teaching/start.sh
COPY nginx.conf /etc/nginx/nginx.conf
COPY html /usr/share/nginx/html

EXPOSE 8888

WORKDIR /enlightenment_teaching

ENTRYPOINT ["/bin/bash"]

CMD ["start.sh"]