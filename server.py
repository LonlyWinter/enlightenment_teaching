# -*- coding: UTF-8 -*-
# author: winter
# cython: language_level=3

# %%
from paddlespeech.cli.tts.infer import TTSExecutor
from fastapi.staticfiles import StaticFiles
from fastapi import FastAPI
from pydantic import BaseModel
from paddleocr import PaddleOCR
from PIL import Image
from io import BytesIO
import numpy as np
import base64
import random
import time
import os
# %%
ocr_en = PaddleOCR(lang='en')
ocr_ch = PaddleOCR(lang='ch')
tts = TTSExecutor()
tts_conf = {
    "en": {
        "am": "fastspeech2_ljspeech",
        "voc": "pwgan_ljspeech",
    },
    # "zh": {
    #     "am": "fastspeech2_csmsc",
    #     "voc": "hifigan_csmsc",
    # }
}
dir_static = os.getcwd()

app_fastapi = FastAPI(docs_url=None)
app_fastapi.mount(
    "/tts_result",
    StaticFiles(directory=dir_static),
    name="tts_result"
)

class OcrArgs(BaseModel):
    token: str
    img: str
    lang: str

@app_fastapi.post("/ocr")
def ocr_img(args: OcrArgs):
    if args.token != "winter_lonely@foxmail.com":
        return {
            "status": False,
            "msg": "授权失败",
            "time": time.time()
        }
    if args.lang not in ("ch", "en"):
        return {
            "status": False,
            "msg": "语言错误",
            "time": time.time()
        }
    try:
        im_bytes = base64.b64decode(args.img.split(",", 1)[-1])
        im: Image.Image = Image.open(BytesIO(im_bytes))
        im1 = Image.new(
            mode="RGB",
            size=im.size,
            color=(255, 255, 255)
        )
        im1.paste(im, (0, 0), mask=im)
        im_data = np.asarray(im1)
        if args.lang == "en":
            data = ocr_en.ocr(im_data, cls=False)
        else:
            data = ocr_ch.ocr(im_data, cls=False)
        data_res = list()
        for idx in range(len(data)):
            res = data[idx]
            for line in res:
                t = list(line[1])
                t.append(line[0])
                data_res.append(t)
        res = {
            "status": True,
            "msg": "识别成功",
            "time": time.time(),
            "data": data_res
        }
    except Exception as e:
        res = {
            "status": False,
            "msg": str(e),
            "time": time.time(),
        }
    return res


class TTSArgs(BaseModel):
    token: str
    text: str
    lang: str

@app_fastapi.post("/tts")
def ocr_img(args: TTSArgs):
    if args.token != "winter_lonely@foxmail.com":
        return {
            "status": False,
            "msg": "授权失败",
            "time": time.time()
        }
    # if args.lang not in ("ch", "en"):
    if args.lang != "en":
        return {
            "status": False,
            "msg": "语言错误",
            "time": time.time()
        }
    try:
        file_name_temp = "tts.{}.wav".format(hash("{}.{}".format(args.text, args.lang))).replace("-", "0")
        file_temp = os.path.join(dir_static, file_name_temp)
        if not os.path.exists(file_temp):
            tts(
                text=args.text,
                output=file_temp,
                use_onnx=True,
                cpu_threads=2,
                lang=args.lang,
                **tts_conf[args.lang]
            )
            t_now = time.time()
            for f in os.listdir(dir_static):
                if not (f.endswith(".wav") and f.startswith("tts")):
                    continue
                f = os.path.join(dir_static, f)
                t = os.path.getctime(f)
                if (t_now - t) < 7200:
                    continue
                os.system("rm -rf \"{}\"".format(f))

        res = {
            "status": True,
            "msg": "识别成功",
            "time": time.time(),
            "data": file_name_temp
        }
    except Exception as e:
        res = {
            "status": False,
            "msg": str(e),
            "time": time.time(),
        }
    return res
