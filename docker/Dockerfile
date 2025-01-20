FROM registry.openanolis.cn/openanolis/nginx:1.14.1-8.6

RUN dnf -y install mesa-libGL make cmake gcc gcc-c++ sqlite-devel openssl-devel bzip2-devel libffi-devel zlib-devel xz-devel wget pkg-config \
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
    && python3.7 -m pip install paddlepaddle paddleocr paddlespeech fastapi pydantic uvicorn gunicorn cython -i https://mirrors.westlake.edu.cn/pypi/simple \
    && cd .. \
    && rm -rf Python-3.7.13 \
    && rm -rf Python-3.7.13.tgz \
    && mkdir /enlightenment_teaching \
    && python3.7 <<EOF
from paddlespeech.cli.tts.infer import TTSExecutor
from paddleocr import PaddleOCR
import os
ocr_en = PaddleOCR(lang='en')
ocr_ch = PaddleOCR(lang='ch')
tts = TTSExecutor()
tss_conf = {
    "en": {
        "am": "fastspeech2_ljspeech",
        "voc": "pwgan_ljspeech",
        "text": "hello word"
    },
    # "zh": {
    #     "am": "fastspeech2_csmsc",
    #     "voc": "hifigan_csmsc",
    #     "text": "你好"
    # }
}
f = "output.wav"
for lang in tss_conf.keys():
    tts(
        output=f,
        use_onnx=True,
        cpu_threads=2,
        lang=lang,
        **tss_conf[lang]
    )
os.system("rm -rf {}".format(f))
print("Paddle Init Complete !")
EOF

COPY server.cpython-37m-x86_64-linux-gnu.so /enlightenment_teaching/server.cpython-37m-x86_64-linux-gnu.so
COPY start.sh /enlightenment_teaching/start.sh
COPY nginx.conf /etc/nginx/nginx.conf
COPY html /usr/share/nginx/html

EXPOSE 8888

WORKDIR /enlightenment_teaching

ENTRYPOINT ["/bin/bash"]

CMD ["start.sh"]