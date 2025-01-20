
import { notification } from 'antd';
import axios from "axios";

export const ocr = (img, lang, func) => {
    // console.log(lang, img);
    return axios.post("/api/ocr", {
        token: "winter_lonely@foxmail.com",
        img: img,
        lang: lang,
    }).then(function(data_res){
        // console.log("ocr", data_res);
        const data = data_res.data;
        if (!data.status){
            notification['error']({
                duration: 1,
                message: data.msg,
                description: null
            });
        } else {
            func(data.data)
        }
    }).catch((v)=>{
        console.log(v);
        notification['error']({
            duration: null,
            message: "网络错误",
            description: v.message
        });
    });
}


export const tts = (text, lang, func) => {
    // console.log(lang, img);
    return axios.post("/api/tts", {
        token: "winter_lonely@foxmail.com",
        text: text,
        lang: lang,
    }).then(function(data_res){
        // console.log("ocr", data_res);
        const data = data_res.data;
        if (!data.status){
            notification['error']({
                duration: 1,
                message: data.msg,
                description: null
            });
        } else {
            func("/api/tts_result/" + data.data)
        }
    }).catch((v)=>{
        console.log(v);
        notification['error']({
            duration: null,
            message: "网络错误",
            description: v.message
        });
    });
}