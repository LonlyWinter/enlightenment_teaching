import React, { useState, useRef } from 'react';
import { Button, Slider, notification } from 'antd';
import SignatureCanvas from 'react-signature-canvas';
import { ocr, tts } from '../server';
import './read.css';


const img_to_base64 = (img)=>{
    var canvas = document.createElement("canvas");
    canvas.width = img.width;
    canvas.height = img.height;
    var ctx = canvas.getContext("2d");
    ctx.drawImage(img, 0, 0, canvas.width, canvas.height);
    return canvas.toDataURL();
}

export const ReadApp = (props) => {
    const ref = useRef();
    const [img_text_data, set_img_text_data] = useState([]);

    const seg = ()=> {
        const img = img_to_base64(ref.current);
        ocr(
            img,
            "en",
            set_img_text_data
        )
    }

    const read_single = (text) => {
        tts(
            text,
            "en",
            function(data){
                // console.log(data);
                const ele = document.createElement("audio");
                ele.src = data;
                const audio_context = new AudioContext();
                const source = audio_context.createMediaElementSource(ele);
                source.connect(audio_context.destination);
                ele.play();
            }
        )
    }


    return <>
    <div style={{
        width: 380,
        margin: '0 auto'
    }} >
        <div>
            <img
                ref={ref}
                src={process.env.PUBLIC_URL + "assets/book.jpg"}
                useMap="#readapp_img_map"
            />
            <map name="readapp_img_map" >
                {img_text_data.map((v)=>{
                    return <area
                        style={{
                            "cursor": "pointer"
                        }}
                        key={"img_key_" + v[0]}
                        shape="rect"
                        coords={v[2][0] + "," + v[2][2]}
                        text={v[0]}
                        onClick={()=>read_single(v[0])}
                    />;
                })}
            </map>
        </div>
        <div style={{
            width: 60,
            margin: '0 auto'
        }} >
            <Button onClick={seg} >识别</Button>
        </div>
        {img_text_data.join("\n\n")}
    </div>
    </>;
}