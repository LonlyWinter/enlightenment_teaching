# Enlightenment Teaching

启蒙教学
1、英语朗读：上传英语课本截图，可以将内部的英语识别出来，点击对应段落可以朗读
2、书写矫正：手写英文/中文并识别

## dev

### init

``` bash
podman run -itd --user 0 --name enlightenment_teaching -p 3000:3000 -v `pwd`:/enlightenment_teaching node
podman exec -it enlightenment_teaching /bin/bash
cd enlightenment_teaching/
yarn init
yarn add @alitajs/antd-mobile-plus

docker pull registry.openanolis.cn/openanolis/nginx:1.14.1-8.6
podman run -itd --name enlightenment_teaching_nginx -p 8080:80 -v /root/tasks/enlightenment_teaching/nginx.conf:/etc/nginx/nginx.conf registry.openanolis.cn/openanolis/nginx:1.14.1-8.6

ma create -n paddle
ma activate paddle
ma install python=3.7 -c conda-forge
pip install paddlepaddle paddleocr paddlespeech fastapi pydantic uvicorn gunicorn cython ipykernel

gunicorn -w 2 -k uvicorn.workers.UvicornWorker --timeout 600 --keep-alive 600 --limit-request-fields 262144 --limit-request-field_size 0 --graceful-timeout 600  -b 0.0.0.0:3664 server:app_fastapi
```


### packages

- [react-signature-canvas](https://www.npmjs.com/package/react-signature-canvas)
- [Ant Design](https://ant-design.antgroup.com/components/overview-cn)
- [PaddleOCR](https://paddlepaddle.github.io/PaddleOCR/main/quick_start.html)
- [PaddleSpeech](https://github.com/PaddlePaddle/PaddleSpeech)

### build
``` bash
podman exec -it enlightenment_teaching /bin/bash
cd enlightenment_teaching/
yarn build

python setup.py build_ext --inplace


```


## License

[AGPLv3](./LICENSE)

## Author

winter <winter_lonely@foxmail.com>
