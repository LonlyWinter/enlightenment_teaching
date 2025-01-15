# -*- coding: UTF-8 -*-
# author: winter
# cython: language_level=3

# %%
from fastapi import FastAPI
from pydantic import BaseModel
from paddleocr import PaddleOCR
from PIL import Image
from io import BytesIO
import numpy as np
import base64
import time
# %%
ocr_en = PaddleOCR(lang='en')
ocr_ch = PaddleOCR(lang='ch')

app_fastapi = FastAPI(docs_url=None)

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
            data = ocr_en.ocr(im_data, det=False, cls=False)
        else:
            data = ocr_ch.ocr(im_data, det=False, cls=False)
        data_res = list()
        for idx in range(len(data)):
            res = data[idx]
            for line in res:
                data_res.append(line)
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
